---
title: "Transitioning between PMS"
permalink: "transitioning-between-management-systems"
article_id: "388498000006733145"
source: "https://help.pricelabs.co/portal/en/kb/articles/transitioning-between-management-systems"
category: "dynamic-pricing/integration/general"
updated: "2026-12-15"
created: "2019-09-27"
tags: "new system, switching to a new pms, new pms, adding channel manager, moving to a new pms, changing pms, duplicate listings, transitioning between pms, switch"
---

# Transitioning between PMS

If you're switching to a new PMS or moving from a direct Airbnb, Vrbo, Houfy, or Booking.com connection to a PMS, here’s how to transition your listings in PriceLabs seamlessly without losing settings or disrupting your pricing updates.

## Before You Start

Before proceeding with the integration, keep the following in mind:
1. If you're migrating from one PMS to another, ensure historical reservation data from your old PMS has been imported into your new PMS. This ensures your Portfolio Analytics remains accurate and complete.

2. **Billing after transitioning **: Since we count for unique listings, synced during a billing period, your invoice will likely have double the listing count. When you get your invoice, please email us ([support@pricelabs.co](mailto:support@pricelabs.co)) & we'll amend it to only reflect the listings from one system.

3. If your PMS is not connected to Airbnb & you want to continue using PriceLabs to update rates/stay for your Airbnb listing. You will want to keep these listings connected. Do not turn off the sync in this case.

# Step-by-Step Transition Guide:

1. **Integrate your new PMS with PriceLabs**

  1. Go to our [**Integrations page**](https://help.pricelabs.co/portal/en/kb/articles/available-integrations) and locate the specific instructions for your new PMS to import your listings into PriceLabs.
  2. After import, your dashboard will display listings from both the old and new systems.

2. **Map Old Listings to New Listings**

  1. Map your old and new listings by following this guide on **[Mapping Listings From Different Channels](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings)**
  2. When mapping, you can choose to copy all the customizations listed below from the parent listings to the child listing. Ensure to check ALL four checkboxes.
    1. Minimum, Base, and Maximum Prices
    2. Listing-level customizations and Date Specific Overrides
    3. Group/Sub Group assignments
    4. Merge parent's Notes and Reminders with child's
**![image](https://help.pricelabs.co/galleryDocuments/edbsn2d5cfea4ce1de8493978e312c26fa234eb644185c6a39a71116f00f05dd456006034363fb413331d5744ba49c6546197?inline=true)

**

  3. The old PMS listing becomes the “**parent listing**”, and the new PMS listing becomes the “**child ****listing**.”
  4. After mapping, check your new listings in the Multi-Calendar page to confirm that prices look consistent.
**  Important Note:  **
    1. Account-level customizations **won’t transfer automatically**. Please set them up manually.
    2. If you're migrating from one PMS to another, be sure to export your historical reservation data from the old PMS and import it into the new one. This ensures your Portfolio Analytics remains accurate and complete.

3. **Turn On Sync for New Listings**

  1. Click “**Sync Now**” at the listing or account level for your **New Listings**.
  2. After a few minutes, verify that prices appear correctly in your new PMS calendar.

4. **Turn Off Sync for Old Listings**

  1. Once your new listings are confirmed to be syncing correctly, **turn off sync for the old listings.
**
  2. This will prompt you to choose how to handle child listings. Choose one of the following:

    1. "**Un-map All Child Listings**" if you no longer want the new listing mapped or if there are no other listings to keep mapped,

    2. "**Disable Child Listing Sync**" if you want to turn off sync for the new listing too and keep it mapped as a child,

      1. Not recommended if you want to remove the old listing, select option i or iii instead.

    3.  "**Promote Another Child Listing to Parent**" then select your **New Listing** and click **Select **if you have other listings still mapped with the new listing.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0ae88788e01b7e967c84289a2f82174ddee5d739582491fa66b3d476f98890db85473999d7e98a3ee4289d43c60e4148?inline=true)

      1. If you selected "**Promote Another Child Listing to Parent**" select the appropriate option and then click **Select**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd4cd50264318197aab4eb3dafbb0118255921686dbbc458316f722ea17ab9203d4633a852ab01f2b42fe9b1906d5e9a8?inline=true)

5. Remove Old Listings (Optional)

  1. Ensure historical reservation data from your old PMS has been imported into your new PMS before removal.
  2. If not, **keep old listings** in PriceLabs for continued access to historical data in **Portfolio Analytics**.
  3. When ready:

    1. Switch off the ‘**Sync Prices**’ toggle for old listings.
    2. Unmap the listings following the steps mentioned [**here**](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings#How_to_Unmap_listings)
    3. Follow steps in this guide to remove listings: [**How to Remove listing(s) from Your Dashboard**](https://help.pricelabs.co/portal/en/kb/articles/remove-listing)

**Video Tutorial**
