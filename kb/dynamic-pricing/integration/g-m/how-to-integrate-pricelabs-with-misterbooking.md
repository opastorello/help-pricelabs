---
title: "How to Integrate PriceLabs with MisterBooking"
permalink: "how-to-integrate-pricelabs-with-misterbooking"
article_id: "388498000278500045"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-misterbooking"
category: "dynamic-pricing/integration/g-m"
updated: "2026-12-11"
created: "2024-12-09"
tags: "pms integration, misterbooking, integrations, mister booking"
---

# How to Integrate PriceLabs with MisterBooking

PriceLabs can send **daily ****rates and minimum stay restriction** to MisterBooking for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. PriceLabs supports **pricing per room type** only. If you need **occupancy-based pricing**, please contact our team at [support@pricelabs.co
](http://support@pricelabs.co/)
2. PriceLabs will update rates for up to **366 days** if the **rates or availability in Misterbooking** are set for less than **366 days**.

3. If setting up min-stay in PriceLabs, the Update Type of the relevant rate plans must be set to “Price and Restrictions” (instead of just “Price”). Please see: [Changing and Reviewing the Default Rate Plan
](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-misterbooking#Changing_and_Reviewing_the_Default_Rate_Plan)
4. Once you connected listings to PriceLabs, you need to get in touch with Misterbooking so they push the availability and reservations for 365 days before we can open the calendars

## Step 1: Prepare Your MisterBooking Account

1. Contact MisterBooking support to request your **MisterBooking Hotel ID
**
2. Once you receive your Hotel ID, proceed with the steps below

## Step 2: Connecting MisterBooking to PriceLabs

1. Log into **PriceLabs**.

2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).

3. Select "**PMS / Channel Manager**" and choose "**MisterBooking**" from the dropdown.

4. Enter your **MisterBooking **Hotel ID and click Connect
![image](https://help.pricelabs.co/galleryDocuments/edbsn7cee4b9ec13ce2cdca161b499a774ae9c69a82ded2d1cffd59d49663c63c59d2d78ab741f38aa6b8925b7dd9c92406b1?inline=true)
5. Once connected, your **MisterBooking **listings will appear in your PriceLabs dashboard.

6. **Important**: Reach out to Misterbooking so they push the availability and reservations for 365 days before we can open the calendars

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your **MisterBooking **account to verify updates

## Rate Plan Offset Adjustments
PriceLabs can update all parent rate plans in MisterBooking for a given property. A **default rate plan** is required for your MisterBooking property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen

![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage** to the rate plans. There are 3 options under **'Update Type'**:

  1. **Price and Restrictions**: Updates both the price and minimum stay restrictions for the rate plan.

  2. **Price**: Updates only the daily price.

  3. **None**: Skips the rate plan entirely.![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.

## Next Steps

✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-MisterBooking integration should run smoothly!
