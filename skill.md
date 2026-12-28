# Skill: PriceLabs Knowledge Base

## Overview

Local markdown mirror of the public PriceLabs Knowledge Base
([help.pricelabs.co/portal/en/kb/pricelabs](https://help.pricelabs.co/portal/en/kb/pricelabs)).
PriceLabs is a revenue-management platform for short-term rentals:
automated dynamic pricing, portfolio analytics, market research and
listing optimization.

Articles are in English (portal originals) and synced daily via
GitHub Actions (`update_docs.py`).

> **Live reference:** `README.md` is regenerated on every sync with the
> complete article list (file, title, date and source link) — CI keeps it
> up to date. `catalog.json` holds the same index as JSON.

---

## Navigation

```
help-pricelabs/
├── kb/                → articles in markdown, mirroring the portal tree
├── catalog.json       → full index: categories + articles (id, permalink, URL)
├── README.md          → human-readable index by category
└── update_docs.py     → sync tool (Zoho Desk portal → markdown)
```

Each file in `kb/` has YAML frontmatter:

```yaml
---
title: "How to Integrate PriceLabs with Airbnb"
permalink: "how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration"
article_id: "388498000176000620"
source: "https://help.pricelabs.co/portal/en/kb/articles/..."   # official URL
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-15"
created: "2023-12-14"
tags: "reconnect airbnb, reconnect, airbnb import, airbnb"
---
```

**Finding an article:**
1. Start from `README.md` (category section) or `catalog.json`.
2. Search by text: `grep -ri "minimum stay" kb/`
3. Search by integration (PMS/channel): `kb/dynamic-pricing/integration/<letter>/`
4. The file name is the article's ASCII-safe slug; the original permalink and
   official URL are in the frontmatter (`permalink:` / `source:`).

---

## Categories and Capabilities

### 1. Getting Started with PriceLabs (`kb/getting-started-with-pricelabs/`)
- Account creation, listing import, first price sync
- Overview of PriceLabs products

### 2. Dynamic Pricing (`kb/dynamic-pricing/`) — largest section
Daily automated rate and minimum-stay updates, based on market data and
listing performance.

- **Basic Setup** (`basic-setup/`) — initial setup, Airbnb/VRBO/Booking.com integration
- **Customizations** (`customizations/`) — per-listing customizations:
  - `overview/` — customization overview
  - `stay-restrictions/` — check-in/out restrictions, days of week
  - `general/` — weekly/monthly discounts, extra-person fees
  - `seasonal-and-minimum-prices/` — minimum prices by season
  - `advanced-customizations/` — length-of-stay pricing, etc.
  - `bulk-customizations/` — apply customizations in bulk
- **Integrations** (`integration/`) — "How to Integrate PriceLabs with X"
  guides for each PMS/channel manager, grouped by initial:
  `general/`, `a-f/`, `g-m/`, `n-s/`, `t-z/`, `0-9/`
  - General rule: integrate with the PMS/channel manager, not directly with
    the channel (Airbnb/VRBO), when an intermediary exists.
  - Check `integration/general/` before connecting (e.g. whether a PMS is
    already connected to the channel account).
- **Algorithm** (`algorithm/`) — how the algorithm sets prices
- **Pricing Dashboard** (`pricing-dashboard/`) — reading the dashboard
- **Price Calculations** (`price-calculations/`) — rate calculation, fees
- **Pricing Strategies** (`pricing-strategies/`) — strategies and pricing recipes
- **PriceLabs for Hotels** (`pricelabs-for-hotels/`)
- **Manage Listings** (`manage-listings/`) — import/pause listings
- **DP FAQs** (`dp-faqs/`) — Dynamic Pricing FAQs

### 3. Portfolio Analytics (`kb/portfolio-analytics/`)
Real-time portfolio KPI reports.

- `basics/` — core concepts
- `kpis-historic-reports/` — KPIs and historic reports
- `pacing-reports/` — pacing reports
- `owner-analytics/` — owner analytics (BETA)
- `report-builder-1/` — build custom reports
- `bookings-report/` — bookings report

### 4. Market Research (`kb/market-dashboards/`)
- `market-dashboard/` — market dashboards by region
- `revenue-estimator-pro/` — revenue estimation
- `mr-faqs/` — market research FAQs

### 5. Listing Optimizer (`kb/listing-optimizer/`)
AI insights to improve listing content and ranking: dashboard, listing
quality, competition, reviews and re-run.

### 6. Pricing and Billing (`kb/pricing-and-billing/`)
Plans, subscriptions, invoices, taxes and cancellation — Dynamic Pricing,
Market Dashboard, Revenue Estimator Pro and Listing Optimizer.

### 7. Account (`kb/account/`)
- `settings/` — profile, MFA, team access, price-evolution logs,
  timed sync, MCP/AI connector
- `troubleshooting/` — desktop/mobile app, account without listing
- `logs/` — configuration change logs
- `free-tools/` — BookingAnalyzer, dark mode

---

## Updating the mirror

```bash
python update_docs.py                       # everything (485 articles)
python update_docs.py --dry-run             # preview changes only
python update_docs.py --category a-f        # only categories whose path contains "a-f"
python update_readme.py                     # regenerate README from kb/
```

The sync tool uses the portal's public Zoho Desk API (no authentication):
category tree → article list per category (pages of 100) → article by
permalink. No cookies or credentials involved.

## Notes

- Articles are a faithful mirror of the portal; when in doubt, the
  `source:` URL in the frontmatter is authoritative.
- HTML→markdown conversion preserves headings, lists, tables, links and
  images. A few articles use nested portal-editor HTML, which can leave
  cosmetic artifacts (broken `**`) in rare spots.
- PriceLabs API documentation (not covered by this KB) lives separately
  from the help portal.
