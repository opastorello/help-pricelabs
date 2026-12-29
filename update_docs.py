#!/usr/bin/env python3
"""
PriceLabs Knowledge Base Updater
================================
Mirrors the public PriceLabs Knowledge Base (Zoho Desk Help Center) into
local markdown, syncing against help.pricelabs.co on every run.

USAGE:
  python update_docs.py                          # update everything
  python update_docs.py --dry-run                # show changes without saving
  python update_docs.py --category dynamic-pricing   # one category (path substring)
  python update_docs.py --workers 10

SOURCE:
  Public portal (no authentication) at help.pricelabs.co/portal/en/kb/pricelabs.
  Flow: categoryTreeByPermalink -> kbArticles per category -> articleByPermalink.
  Output: kb/<category-path>/<article-permalink>.md + catalog.json
"""

import argparse
import hashlib
import json
import os
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone, timedelta
from html.parser import HTMLParser

BRT = timezone(timedelta(hours=-3))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PORTAL_BASE = 'https://help.pricelabs.co'
ROOT_PERMALINK = 'pricelabs'
LOCALE = 'en'
PAGE_LIMIT = 100          # maximo aceito pela API do portal
DEFAULT_WORKERS = 20
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3

# Help Center portalId (Zoho Desk). Fallback used if it cannot be discovered
# from the landing page; the API rejects requests without it.
FALLBACK_PORTAL_ID = 'edbsn6a65fb6613ecea25e5f9bd24b59e7efe893c288067b94478e444869f81bf1b85'

_print_lock = threading.Lock()


def safe_print(*args, **kwargs):
    with _print_lock:
        print(*args, **kwargs)


# ── HTTP ──────────────────────────────────────────────────────────────────────

def http_get(url, retries=MAX_RETRIES):
    """GET com retry/backoff. Retorna bytes do corpo."""
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'application/json, text/html',
            })
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
                return resp.read()
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            last_err = e
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    raise last_err


def fetch_json(url):
    return json.loads(http_get(url).decode('utf-8'))


def discover_portal_id():
    """Discover the portalId from the Help Center landing page."""
    try:
        html = http_get(f'{PORTAL_BASE}/portal/en/kb/{ROOT_PERMALINK}').decode('utf-8', errors='ignore')
        m = re.search(r'portalId=([a-f0-9]{32,})', html)
        if m:
            return m.group(1)
    except Exception as e:
        safe_print(f"  [!] Could not discover portalId ({e}); using fallback.")
    return FALLBACK_PORTAL_ID


def api_url(path, **params):
    params = {k: v for k, v in params.items() if v not in (None, '')}
    query = '&'.join(f'{k}={urllib.parse.quote(str(v), safe="")}' for k, v in params.items())
    return f'{PORTAL_BASE}/portal/api{path}?{query}'


# ── Portal API ────────────────────────────────────────────────────────────────

def fetch_category_tree(portal_id):
    data = fetch_json(api_url(
        '/kbRootCategories/categoryTreeByPermalink',
        portalId=portal_id, include='articlesCount,followersCount',
        permalink=ROOT_PERMALINK, locale=LOCALE))
    return data


def flatten_tree(node, path=(), out=None):
    """Find every category that carries articles, with its permalink path."""
    if out is None:
        out = []
    try:
        count = int(node.get('articlesCount') or 0)
    except (TypeError, ValueError):
        count = 0
    name = node.get('translatedName') or node.get('name') or node.get('permalink')
    # The path includes the permalinks of all ancestors (except the
    # 'pricelabs' root) plus this node's own permalink.
    own_path = path if node.get('permalink') == ROOT_PERMALINK else path + (node.get('permalink'),)
    entry = {
        'id': node.get('id'),
        'name': name,
        'permalink': node.get('permalink'),
        'description': node.get('translatedDescription') or node.get('description') or '',
        'articlesCount': count,
        'path': list(own_path),
        'webUrl': node.get('webUrl'),
    }
    if count > 0:
        out.append(entry)
    for child in node.get('child') or []:
        flatten_tree(child, own_path, out)
    return out


def list_articles(portal_id, category_id):
    """List all articles in a category (paginated, 100 per page)."""
    articles = []
    offset = 0
    while True:
        data = fetch_json(api_url(
            '/kbArticles', portalId=portal_id, categoryId=category_id,
            locale=LOCALE, **{'from': offset, 'limit': PAGE_LIMIT}))
        batch = data.get('data') or []
        articles.extend(batch)
        if len(batch) < PAGE_LIMIT:
            break
        offset += PAGE_LIMIT
    return articles


def fetch_article(portal_id, permalink):
    data = fetch_json(api_url(
        '/kbArticles/articleByPermalink', portalId=portal_id,
        permalink=permalink, locale=LOCALE,
        **{'include': 'articleSummary'}))
    return data


# ── HTML → Markdown ───────────────────────────────────────────────────────────

class HTMLToMarkdown(HTMLParser):
    SKIP_TAGS = {'script', 'style', 'noscript'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.result = []
        self._tag_stack = []
        self._list_stack = []
        self._list_counter = []
        self._in_code = False
        self._in_pre = False
        self._in_table = False
        self._table_rows = []
        self._current_row = []
        self._current_cell = None
        self._skip_depth = 0
        self._link_href = None

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        attrs = dict(attrs)
        self._tag_stack.append(tag)
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.result.append('\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p':
            self.result.append('\n\n')
        elif tag == 'br':
            self.result.append('  \n')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code' and not self._in_pre:
            self._in_code = True
            self.result.append('`')
        elif tag == 'pre':
            self._in_pre = True
            self.result.append('\n```\n')
        elif tag == 'ul':
            self._list_stack.append('ul')
            self._list_counter.append(0)
        elif tag == 'ol':
            self._list_stack.append('ol')
            self._list_counter.append(0)
        elif tag == 'li':
            if self._list_stack:
                kind = self._list_stack[-1]
                indent = '  ' * (len(self._list_stack) - 1)
                if kind == 'ul':
                    self.result.append(f'\n{indent}- ')
                else:
                    self._list_counter[-1] += 1
                    self.result.append(f'\n{indent}{self._list_counter[-1]}. ')
        elif tag == 'a':
            self._link_href = attrs.get('href', '')
            self.result.append('[')
        elif tag == 'table':
            self._in_table = True
            self._table_rows = []
        elif tag == 'tr':
            self._current_row = []
        elif tag in ('td', 'th'):
            self._current_cell = []
        elif tag == 'blockquote':
            self.result.append('\n> ')
        elif tag == 'hr':
            self.result.append('\n---\n')
        elif tag == 'img':
            alt = attrs.get('alt', 'image')
            src = attrs.get('src', '')
            if src:
                self.result.append(f'![{alt}]({src})')

    def handle_endtag(self, tag):
        if tag in self.SKIP_TAGS and self._skip_depth:
            self._skip_depth -= 1
            return
        if self._skip_depth:
            return
        if self._tag_stack and self._tag_stack[-1] == tag:
            self._tag_stack.pop()
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.result.append('\n')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code' and not self._in_pre:
            self._in_code = False
            self.result.append('`')
        elif tag == 'pre':
            self._in_pre = False
            self.result.append('\n```\n')
        elif tag in ('ul', 'ol'):
            if self._list_stack:
                self._list_stack.pop()
                self._list_counter.pop()
            self.result.append('\n')
        elif tag == 'a':
            self.result.append(f']({self._link_href or ""})')
            self._link_href = None
        elif tag in ('td', 'th'):
            if self._current_cell is not None:
                self._current_row.append(''.join(self._current_cell).strip())
                self._current_cell = None
        elif tag == 'tr':
            if self._current_row:
                self._table_rows.append(self._current_row)
        elif tag == 'table':
            self._in_table = False
            self._render_table()
        elif tag == 'p':
            self.result.append('\n')

    def handle_data(self, data):
        if self._skip_depth:
            return
        if self._current_cell is not None:
            self._current_cell.append(data)
        else:
            self.result.append(data)

    def _render_table(self):
        if not self._table_rows:
            return
        self.result.append('\n')
        for i, row in enumerate(self._table_rows):
            self.result.append('| ' + ' | '.join(c.replace('|', '\\|') for c in row) + ' |\n')
            if i == 0:
                self.result.append('|' + '---|' * len(row) + '\n')
        self.result.append('\n')

    def get_markdown(self):
        text = ''.join(self.result)
        text = re.sub(r'[ \t]+\n', '\n', text)     # strip trailing spaces
        text = re.sub(r'\n{3,}', '\n\n', text)     # max 2 consecutive newlines
        text = re.sub(r'^(\s*)- \s*$', '', text, flags=re.M)  # drop empty bullets
        return text.strip()


def html_to_markdown(html):
    parser = HTMLToMarkdown()
    parser.feed(html or '')
    return parser.get_markdown()


# ── Markdown builders ─────────────────────────────────────────────────────────

def _yaml_escape(value):
    return '"' + str(value).replace('\\', '\\\\').replace('"', '\\"') + '"'


def article_to_markdown(article, category_path):
    title = article.get('title') or article.get('permalink') or 'Untitled'
    body = html_to_markdown(article.get('answer') or '')
    frontmatter = [
        '---',
        f'title: {_yaml_escape(title)}',
        f'permalink: {_yaml_escape(article.get("permalink", ""))}',
        f'article_id: {_yaml_escape(article.get("id", ""))}',
        f'source: {_yaml_escape(article.get("webUrl", ""))}',
        f'category: {_yaml_escape("/".join(category_path))}',
        f'updated: {_yaml_escape((article.get("modifiedTime") or "")[:10])}',
        f'created: {_yaml_escape((article.get("createdTime") or "")[:10])}',
    ]
    if article.get('tags'):
        frontmatter.append(f'tags: {_yaml_escape(", ".join(article["tags"]))}')
    frontmatter.append('---')
    return '\n'.join(frontmatter) + f'\n\n# {title}\n\n{body}\n'


# ── File helpers ──────────────────────────────────────────────────────────────

def file_hash(content):
    return hashlib.md5(content.encode('utf-8')).hexdigest()


def slugify_filename(permalink):
    """ASCII-safe file name; the original permalink goes in the frontmatter."""
    normalized = unicodedata.normalize('NFKD', permalink)
    ascii_text = normalized.encode('ascii', 'ignore').decode('ascii')
    slug = re.sub(r'[^a-z0-9]+', '-', ascii_text.lower()).strip('-')
    return slug or 'article'


def write_if_changed(filepath, content, dry_run):
    """Return 'new' | 'updated' | 'unchanged'."""
    if os.path.exists(filepath):
        with open(filepath, encoding='utf-8') as f:
            if file_hash(f.read()) == file_hash(content):
                return 'unchanged'
        status = 'updated'
    else:
        status = 'new'
    if not dry_run:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    return status


# ── Main update logic ─────────────────────────────────────────────────────────

def _process_article(summary, category, portal_id, dry_run):
    permalink = summary.get('permalink')
    if not permalink:
        return ('unchanged', None)
    try:
        article = fetch_article(portal_id, permalink)
        markdown = article_to_markdown(article, category['path'])
        folder = os.path.join(BASE_DIR, 'kb', *category['path'])
        filename = f'{slugify_filename(permalink)}.md'
        filepath = os.path.join(folder, filename)
        status = write_if_changed(filepath, markdown, dry_run)
        if status != 'unchanged':
            safe_print(f"  [{status.upper()}] {'/'.join(category['path'])}/{filename}")
        return (status, {
            'title': article.get('title'),
            'permalink': permalink,
            'article_id': article.get('id'),
            'source': article.get('webUrl'),
            'category': '/'.join(category['path']),
            'updated': (article.get('modifiedTime') or '')[:10],
            'file': os.path.relpath(filepath, BASE_DIR),
        })
    except Exception as e:
        safe_print(f"  [ERROR] {permalink}: {e}")
        return ('error', None)


def update_categories(categories, portal_id, dry_run, workers):
    totals = {'new': 0, 'updated': 0, 'unchanged': 0, 'errors': 0}
    catalog_articles = []
    for category in categories:
        safe_print(f"[Category] {'/'.join(category['path'])} "
                   f"({category['articlesCount']} articles on the portal)")
        try:
            summaries = list_articles(portal_id, category['id'])
        except Exception as e:
            safe_print(f"  [ERROR] listing category {category['id']}: {e}")
            totals['errors'] += 1
            continue
        safe_print(f"  -> {len(summaries)} articles found")
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futures = {ex.submit(_process_article, s, category, portal_id, dry_run): s
                       for s in summaries}
            for fut in as_completed(futures):
                status, entry = fut.result()
                totals['new' if status == 'new' else 'updated' if status == 'updated'
                       else 'errors' if status == 'error' else 'unchanged'] += 1
                if entry:
                    catalog_articles.append(entry)
    return totals, catalog_articles


def write_catalog(categories, articles, portal_id, dry_run):
    catalog = {
        'generatedAt': datetime.now(BRT).isoformat(timespec='seconds'),
        'portal': f'{PORTAL_BASE}/portal/en/kb/{ROOT_PERMALINK}',
        'portalId': portal_id,
        'locale': LOCALE,
        'categories': categories,
        'articles': sorted(articles, key=lambda a: (a['category'], a['title'].lower(), a['permalink'])),
    }
    path = os.path.join(BASE_DIR, 'catalog.json')
    if os.path.exists(path) and not dry_run:
        try:
            with open(path, encoding='utf-8') as f:
                old = json.load(f)
            if (old.get('categories') == catalog['categories']
                    and old.get('articles') == catalog['articles']):
                safe_print(f"[catalog.json] unchanged — {len(articles)} articles, "
                           f"{len(categories)} categories")
                return
        except (json.JSONDecodeError, OSError):
            pass
    status = write_if_changed(path, json.dumps(catalog, indent=2, ensure_ascii=False) + '\n',
                              dry_run)
    safe_print(f"[catalog.json] {status} — {len(articles)} articles, {len(categories)} categories")


def main():
    parser = argparse.ArgumentParser(description='Update the PriceLabs Knowledge Base')
    parser.add_argument('--dry-run', action='store_true', help='Show changes without saving')
    parser.add_argument('--category', metavar='SUBSTRING',
                        help='Filter categories whose path contains the substring')
    parser.add_argument('--workers', type=int, default=DEFAULT_WORKERS)
    args = parser.parse_args()

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Starting update -- "
          f"{datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S')}")

    portal_id = discover_portal_id()
    print(f"Portal ID: {portal_id}")

    print("Fetching category tree...")
    tree = fetch_category_tree(portal_id)
    categories = flatten_tree(tree)
    if args.category:
        needle = args.category.lower()
        categories = [c for c in categories if needle in '/'.join(c['path']).lower()]
    print(f"Categories with articles: {len(categories)} "
          f"(portal total: {sum(c['articlesCount'] for c in categories)})")

    totals, articles = update_categories(categories, portal_id, args.dry_run, args.workers)
    if args.category:
        print("[catalog.json] skipped (filtered run via --category)")
    else:
        write_catalog(categories, articles, portal_id, args.dry_run)

    print(f"\n{'-' * 40}")
    print(f"  New:        {totals['new']}")
    print(f"  Updated:    {totals['updated']}")
    print(f"  Unchanged:  {totals['unchanged']}")
    print(f"  Errors:     {totals['errors']}")
    if args.dry_run:
        print("  (dry-run: no file was modified)")


if __name__ == '__main__':
    main()
