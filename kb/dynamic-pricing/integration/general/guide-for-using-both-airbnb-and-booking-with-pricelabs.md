---
title: "Guide for using both Airbnb and Booking.com with PriceLabs "
permalink: "guide-for-using-both-airbnb-and-booking-with-pricelabs"
article_id: "388498000353942519"
source: "https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-and-booking-with-pricelabs"
category: "dynamic-pricing/integration/general"
updated: "2026-03-12"
created: "2025-07-11"
tags: "booking, pricing offset, ical, blocked, calendar sync, availability, airbnb"
---

# Guide for using both Airbnb and Booking.com with PriceLabs 

Managing prices across multiple platforms like Airbnb and Booking.com can be challenging, especially when ensuring consistent pricing and avoiding double charges. In this guide, we’ll walk you through the steps to set up your PriceLabs account for both Airbnb and Booking.com, ensuring a seamless pricing strategy across platforms.

## **Before You Start**

Before mapping your listings, be aware that PriceLabs updates prices and minimum stay requirements for:

- **Airbnb**: Up to **540 days** from today.

- **Booking.com**: Up to **720 days** from today.

Since all customizations on a parent listing copy to the child, the difference in pricing windows for Airbnb and Booking.com listings can cause discrepancies. See the **Troubleshooting Common Issues** section below for more details.

## Benefits of Mapping Airbnb and Booking.com Listings

- **Consistent Pricing**: Ensures rate parity across Airbnb and Booking.com.

- **Efficient Management**: Changes made to the parent listing apply to the child automatically.

- **Reduced Monthly Fees**: Child listings are billed at a lower cost. Please see: [Child listings Charges](https://help.pricelabs.co/portal/en/kb/articles/billing#Child_listings_Charges)

## **Set Up Your Airbnb and **Booking.com Listings**:**

**Step 1**: Import your listings from Airbnb following this guide: [**How to Integrate PriceLabs with Airbnb**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration)

**Step 2**: Import your listings from Booking.com – [**How to Integrate PriceLabs with Booking.com**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-booking)

**Step 3**: PriceLabs does not manage availability. You need another tool to ensure that the calendar for your Airbnb and Booking.com is synced. If you aren’t already syncing your calendars, you can use iCal to sync Airbnb and Booking.com availability – [**How to Sync your Airbnb and Booking.com calendars
**](https://help.pricelabs.co/portal/en/kb/articles/how-to-sync-your-airbnb-and-booking-com-calendars)

**IMPORTANT**: Even if your Airbnb and Booking.com are already synced prior connecting them to PriceLabs, please follow the this step again as Booking.com may have removed the sync. 
**Step 4**: Map your Airbnb and Booking.com properties. This ensures rate parity and prevents duplicate charges – [**Mapping Listings From Different Channels
**](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings)

**Step 5**: Due to the different fee structure for Airbnb and Booking.com, some prefer to set different prices for each channels. If you need slight pricing differences between Airbnb and Booking.com, use pricing offsets but ensure that you apply it on the account level. For a detailed guide, please see [**Pricing Offsets**](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings).

## Troubleshooting Common Issues

### Booking.com Delta Push Implementation

To reduce API calls and ensure smooth integration with Booking.com, we use Delta Push. With this process, **rates are only updated if the new calculated rate differs by ******$5 or more****** from the last pushed rate****.
****
**For example:

- **Jan 1:** Price for **Jan 5** is **$100**.
- **Jan 2:** New calculated price for **Jan 5** is **$104** → No update (difference is less than $5).
- **Jan 3:** New calculated price for **Jan 5** is **$108** → Update pushed (difference is $8).

This helps prevent unnecessary updates while keeping pricing accurate.

### iCal Sync Stops Working After Connecting Booking.com

If your iCal sync stops working after connecting Booking.com with PriceLabs, please note that properties connected to PriceLabs are still allowed to use iCal sync, provided they meet Booking.com’s standard eligibility criteria.
However, iCal sync is managed directly by Booking.com. If you experience any issues with iCal syncing to other OTAs, please contact your local Booking.com support team for assistance, as PriceLabs does not have control over the iCal tool.
