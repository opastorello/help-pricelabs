---
title: "Guide for Using Both Airbnb, Booking.com, and Vrbo with PriceLabs"
permalink: "guide-for-using-both-airbnb-booking-com-and-vrbo-with-pricelabs"
article_id: "388498000358515208"
source: "https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-booking-com-and-vrbo-with-pricelabs"
category: "dynamic-pricing/basic-setup"
updated: "2026-02-04"
created: "2025-07-21"
---

# Guide for Using Both Airbnb, Booking.com, and Vrbo with PriceLabs

Managing pricing across multiple platforms—Airbnb, Booking.com, and Vrbo—can be challenging, especially when trying to maintain consistent pricing, apply channel-specific strategies, and avoid double charges. This guide walks you through setting up and managing your PriceLabs account for multi-channel use, helping you create a seamless and efficient pricing workflow.

## Before You Start

Before mapping your listings across platforms, it’s important to understand how far into the future PriceLabs can update prices and minimum stays:

- **Airbnb:** Up to **540 days** from today

- **Vrbo / Booking.com:** Up to **720 days** from today on request

  - (For Vrbo, this is exceptional circumstances because it can take too long to update prices)

Because listing customizations from a **parent listing** are copied to the **child**, mapping across platforms with different pricing windows can lead to discrepancies—especially for dates beyond 365 days. See the Troubleshooting section below for more.

## Benefits of Mapping Listings Across Channels

- **Consistent Pricing:** Maintain rate parity across Airbnb, Vrbo, and Booking.com

- **Efficient Management:** Settings and updates applied to the parent listing automatically sync to child listings

- **Reduced Monthly Fees**: Child listings are billed at a lower cost. Please see: [Child listings Charges](https://help.pricelabs.co/portal/en/kb/articles/billing#Child_listings_Charges)

## How to Set Up Your Listings

### Step 1: Import Listings

- [**Airbnb Integration Guide
**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration)
- [**Vrbo Integration Guide
**](https://help.pricelabs.co/portal/en/kb/articles/vrbo)
- [**Booking.com Integration Guide**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-booking)

### Step 2: Sync Calendars

PriceLabs does **not manage availability**. You need to ensure calendars are synced between platforms. If you're not using a PMS or channel manager for availability sync, use iCal:

- [**iCal: Sync Airbnb & Vrbo
**](https://hello.pricelabs.co/syncing-your-airbnb-and-vrbo-calendars-using-ical/)
- [**iCal: Sync Airbnb & Booking.com**
](https://help.pricelabs.co/portal/en/kb/articles/how-to-sync-your-airbnb-and-booking-com-calendars)

### Step 3: Map Listings for Pricing

Mapping listings from different channels ensures consistent pricing and central management:

-

[**How to Map Listings**](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings)

## Important Mapping Considerations

-

**Always set Vrbo as the Parent Listing**, and Airbnb as the Child

  -

Why? Airbnb and Booking.com does not support the Monthly and Weekly Discount feature. If Airbnb is set as the parent, this can override and erase the Monthly and Weekly Discount on Vrbo or Booking.com listings.

-

**Mapping affects pricing windows:**

  - If **Vrbo or Booking.com is the parent**, PriceLabs will sync rates for **365 days**—these are then copied to the Airbnb child.

  - Airbnb will still display rates beyond 365 days, but they won’t come from PriceLabs unless configured separately.

  - 👉 To avoid incorrect rates beyond 365 days:

    - Go to the Airbnb listing’s calendar in PriceLabs and configure pricing separately for those future dates.

-

**Enable Rounding:**

  - Vrbo rates are rounded to the nearest 5 or 0 by default. Enable rounding for Airbnb and Booking.com to maintain parity.

  - [**How to Enable Rounding**](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing#Rounding:~:text=Advanced%20Customizations.-,Rounding,-(Watch%20Video))

-

**Use Pricing Offsets for Fee Differences:**

  - Airbnb, Booking.com, and Vrbo have different fee structures. You can apply **channel-specific pricing adjustments** via account-level pricing offsets.

  - [**How to Use Pricing Offsets**
](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings)

## Troubleshooting Common Issues

### Prices for days beyond 365 are wrong

1. If VRBO or Booking.com is set as the parent listing, PriceLabs will calculate and send prices for up to 365 days. So, prices on Vrbo, Booking.com or Airbnb may be missing or outdated beyond 365 days.

2. To prevent or fix this: Block dates beyond 365 days on your Vrbo/Airbnb calendar to avoid incorrect pricing.

### Rounded Pricing

- Vrbo prices are rounded to the nearest $5 by default.

- Enable Airbnb rounding to align both platforms' prices.

### Delta Push (Vrbo & Booking.com)

To reduce unnecessary API calls and ensure stable syncing, PriceLabs uses **Delta Push** logic:

-

Prices are only updated if the new calculated price differs by **$5 or more** from the last pushed price.

#### Example:

| Date | Calculated Price | Difference | Update Pushed? |
|---|---|---|---|
| Jan 1 | $100 | – | Yes |
| Jan 2 | $104 | $4 | No |
| Jan 3 | $108 | $8 | Yes |

This ensures optimal performance while keeping prices aligned.

### Unavailable Dates on Vrbo

- Prices will **not be updated** for **unavailable dates** on Vrbo.

- Make sure your availability calendar is clean to avoid price gaps.
