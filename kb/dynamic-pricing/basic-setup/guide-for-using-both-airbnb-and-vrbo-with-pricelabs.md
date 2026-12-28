---
title: "Guide for using both Airbnb and Vrbo with PriceLabs "
permalink: "guide-for-using-both-airbnb-and-vrbo-with-pricelabs"
article_id: "388498000045862857"
source: "https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-and-vrbo-with-pricelabs"
category: "dynamic-pricing/basic-setup"
updated: "2025-10-16"
created: "2021-09-23"
tags: "pricing offset, ical, blocked, calendar sync, availability, vrbo, using airbnb and vrbo, airbnb"
---

# Guide for using both Airbnb and Vrbo with PriceLabs 

Managing prices across multiple platforms like Airbnb and Vrbo can be challenging, especially when ensuring consistent pricing and avoiding double charges. In this guide, we’ll walk you through the steps to set up your PriceLabs account for both Airbnb and Vrbo, ensuring a seamless pricing strategy across platforms.

## **Before You Start**

Before mapping your listings, be aware that PriceLabs updates prices and minimum stay requirements for:

- **Airbnb**: Up to **540 days** from today.

- **Vrbo**: Up to **365 days** from today.

Since all customizations on a parent listing copy to the child, the difference in pricing windows for Airbnb and Vrbo listings can cause discrepancies. See the **Troubleshooting Common Issues** section below for more details.

## **Benefits of Mapping Airbnb and Vrbo Listings**

- **Consistent Pricing**: Ensures rate parity across Airbnb and Vrbo.

- **Efficient Management**: Changes made to the parent listing apply to the child automatically.

- **Reduced Monthly Fees**: Child listings are billed at a lower cost. Please see: [Child listings Charges](https://help.pricelabs.co/portal/en/kb/articles/billing#Child_listings_Charges)

## **Set Up Your Airbnb and Vrbo **Listings**:**

**Step 1**: Import your listings from Airbnb following this guide: [**How to Integrate PriceLabs with Airbnb**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration)

**Step 2**: Import your listings from Vrbo – [**How to Integrate PriceLabs with Vrbo**](https://help.pricelabs.co/portal/en/kb/articles/vrbo)

**Step 3**: PriceLabs does **not** manage availability. You need another tool to ensure that the calendar for your Airbnb and VRBO is synced. If you aren’t already syncing your calendars, you can use **iCal** to sync Airbnb and Vrbo availability – [**Using iCal to Sync Airbnb and Vrbo Calendars**](https://hello.pricelabs.co/syncing-your-airbnb-and-vrbo-calendars-using-ical/)

**Step 4**: Map your Airbnb and Vrbo properties. This ensures rate parity and prevents duplicate charges – [**Mapping Listings From Different Channels**](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings)

🚨 **Important Mapping Considerations:**

- **Set Vrbo as the parent** and Airbnb as the child. When listings are mapped, all settings are copied from the parent to the child. If Airbnb is set as the parent, and because we do not support the Monthly and Weekly Discount feature for Airbnb, it could inadvertently erase the Monthly and Weekly Discount on Vrbo listings. 

- **Enable rounding** to maintain consistent pricing across both platforms. By default, Vrbo rates round to the nearest 5 or 0. To ensure Airbnb matches, enable rounding for Airbnb. You can follow this guide: [**Rounding**](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing#Rounding:~:text=Advanced%20Customizations.-,Rounding,-(Watch%20Video))

**Step 5**: Due to the different fee structure for Airbnb and VRBO, some prefer to set different prices for each channels. If you need slight pricing differences between Airbnb and Vrbo, use **pricing offsets** but ensure that you apply it on the account level. For a detailed guide, please see [**Pricing Offsets**](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings).

## Troubleshooting Common Issues

### Rounded Pricing

Vrbo rates are rounded to the **nearest 5** by default. To match rates with Airbnb, enable rounding for the Airbnb listing. Check our **[step-by-step guide here](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing)**.
### Vrbo Delta Push Implementation

To reduce API calls and ensure smooth integration with Vrbo, we use **Delta Push**. With this process, **rates are only updated if the new calculated rate differs by ******$5 or more****** from the last pushed rate****.**For example:

- **Jan 1:** Price for **Jan 5** is **$100**.
- **Jan 2:** New calculated price for **Jan 5** is **$104** → No update (difference is less than $5).
- **Jan 3:** New calculated price for **Jan 5** is **$108** → Update pushed (difference is $8).

This helps prevent unnecessary updates while keeping pricing accurate.

### Pricing for unavailable dates
We **do not** update prices for **unavailable dates** on Vrbo. If a date is unavailable on Vrbo, its rate will not be updated.
