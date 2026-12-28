---
title: "How to Integrate PriceLabs with Booking Automation"
permalink: "bookingautomation"
article_id: "388498000006733157"
source: "https://help.pricelabs.co/portal/en/kb/articles/bookingautomation"
category: "dynamic-pricing/integration/a-f"
updated: "2025-06-09"
created: "2019-10-24"
tags: "pms integration, bookingautomation"
---

# How to Integrate PriceLabs with Booking Automation

PriceLabs can send **daily rates** and **minimum stay restrictions** to Booking Automation for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/13TuzGIbIxiLEEOvJfiISt4n6kVZCFhgCbPtDaalpr4k/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Booking Automation Account

1. Log into your Booking Automation account.

2. Navigate to **Settings → Properties → Description** **→ Location, **and ensure the **latitude and longitude** are correctly set for each property.

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=hcfvs4bc2019ce36c4f52a10b0f078608e9d6)

3. Set a **Daily Base Rate for each room** via the Calendar page for 1 year from the current date. Here's how:

  1. Go to **Calendar → Daily Price**.
  2. Click any date in the **Daily Rate** row.
  3. On the pop-up, enter your **daily base rate** on the "**Price**" box.

  4. Under "**Set Date Range**", set the **end date to 1 year** from the current date.

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=hcfvs026d7d07d1fb489c8b6da775f0e999ea)

4. Navigate to **Settings → Apps & Integrations → PriceLabs** and tick the **"Enable"** box for the properties you want to connect. Save the page, then copy the **PriceLabs key** (highlighted in yellow).

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=hcfvsd7a647915cc1486283c00f4a5fbf5b6f)

## Step 2. Connecting Booking Automation to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Booking Automation** from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsn701d638dbc9760ea13ba06a8428b2093de6fc96399b9813dfe998a239f10208ecdfc4fb964e43b25b20be20a5804b1d3?inline=true)

4. Enter your **PriceLabs key** on the Auth Key field and click "**Connect**."
5. Once connected, your Booking Automation listings will appear in your PriceLabs dashboard.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your Booking Automation account to verify updates

  1. Your PriceLabs **prices** and **minimum stay restrictions** will appear on the **Booking Automation calendar**

## Troubleshooting Common Issues

### Minimum Stay Restrictions or Pricing Not Updating

If minimum stay or pricing isn’t updating in PriceLabs, check your settings in **Booking Automation**:

1. Navigate to **Settings → Properties → Rooms → Setup
**
  1. Set **Minimum Stay** to **None
**
  2. ****Set **Minimum Price** to **0.00** (or your preferred minimum)

> ![Info](https://static.zohocdn.com/zoho-desk-editor/static/images/info.png/)PriceLabs **cannot** lower these values.

![image](https://help.pricelabs.co/galleryDocuments/edbsn29df973a8402fc97f5eeaa44c6ca0dcb1137e4573c27db4d530ad52d3543f89b9c14c7adcc63127626203f2f7b8169e8?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Booking Automation integration should run smoothly!
