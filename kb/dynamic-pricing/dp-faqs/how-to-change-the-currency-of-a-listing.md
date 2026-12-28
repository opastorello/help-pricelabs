---
title: "How to Change the Currency of a Listing"
permalink: "how-to-change-the-currency-of-a-listing"
article_id: "388498000006733225"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-change-the-currency-of-a-listing"
category: "dynamic-pricing/dp-faqs"
updated: "2025-05-05"
created: "2019-12-19"
tags: "currency"
---

# How to Change the Currency of a Listing

PriceLabs does **not store the currency** of a listing. Instead, we pull this information directly from your PMS, channel manager, or OTA when importing the listing.

## Before You Start

1. You'll need to update the currency in your PMS, channel manager, or OTA, not in PriceLabs.

2. Once you've changed the currency of a listing in your PMS or OTA, this change **won’t automatically reflect** in PriceLabs.

3. For the update to reflect in PriceLabs, please follow the steps below:

## Steps

1. Go to your **[Manage Listings](https://pricelabs.co/mappings)** page.

2. Click the **Add/Reconnect Listing** button for the listing you've updated.

  1. You can click you own PMS from [this link](https://help.pricelabs.co/portal/en/kb/articles/available-integrations) if you need a guide on how to reconnect.

3. The updated currency should now reflect in PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb78e4184ae594585c30814306c233893c95f74c638ac4b421b0a2dd3429a2fb758d66e3824167f0fa24283b57fd2d955?inline=true)

## Additional Notes

1. Fixed price overrides are stored in the original currency. If left unchanged, they can create a conflict when syncing rates, and prices **won’t update correctly** on your listings

  1. After changing the currency, make sure to **remove and re-add any date-level fixed price overrides**.

2. **Alert**: Pushing rates with mismatched currencies can cause a sync failure. Always reconnect your listing and update overrides after changing currencies.
