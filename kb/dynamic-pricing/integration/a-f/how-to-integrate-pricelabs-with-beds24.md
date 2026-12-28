---
title: "How to Integrate PriceLabs with Beds24"
permalink: "how-to-integrate-pricelabs-with-beds24"
article_id: "388498000006733139"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-beds24"
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-03"
created: "2019-09-26"
tags: "pms integration, beds 24, beds24, beds-24"
---

# How to Integrate PriceLabs with Beds24

PriceLabs can send **daily rates** and **minimum stay requirements** to Beds24 for both **single and multi-unit listings **for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Beds24 Account

1. Log into your Beds24 account.

2. Ensure that all your **properties and their rooms are enabled** for synchronization using your PriceLabs API key. Here's how:

  1. Click the cog icon on the left side of the page
![image](https://help.pricelabs.co/galleryDocuments/edbsnca6ad9d3a4da5ffe272131ceb158fe19e9c77f66c3af44948a35313bf14f2d83f7b5e853bdc3d21ebc346e3fc404834d?inline=true) 

  2. Navigate to **Marketplace → PriceLabs**, then tick the "**Enable**" box for your properties.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb9cf4efc1e7d6e115acf78af93f29de070307e0ce69cd62b57a3e6cd7468fb94ca4d1ed838a849e7081662c408eebb13?inline=true)

3. Ensure that the **correct latitude and longitude** are set for each property.

  1. Navigate to **Properties → Description**, then **select the correct listing** from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0330bf37cac198530f879e8e366aa8b0e34634b064c614a0357800c85e8cb743183c867ba2dd4f4a2c5054b7baf09723?inline=true)

  2. Scroll down to **Location **to check the latitude/longitude.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7b303071d9791d9dc2ab3bab299d497c4849980cd06044be1caf4fb178c90ea8191e8c93657f60116158981d36b8dd16?inline=true)

4. Set a **Daily Base Rate for each room** via the [Calendar page](https://beds24.com/control2.php?pagetype=calendar) **for 1 year** from the current date. Here's how:

  1. Go to **Calendar → Daily Price**.
  2. Click on any date on the **Daily Rate** row.
  3. On the pop-up, enter your **daily base rate** on the "**Price**" box.

  4. Under "**Set Date Range**", set the **end date to 1 year** from the current date.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7b303071d9791d9dc2ab3bab299d497cb3bf6bad4fe70e3ffa60876b9d462f67c1de68a8a17a3580cbad92ccd95407e4?inline=true)

5. Ensure there is an inventory of 1 for at least one day on the row.

6. Ensure the correct Bedroom information is defined at the Room Level in Beds24. Navigate to **SETTINGS → PROPERTIES → ROOMS → SETUP → Features** and define Bedrooms.
7. [Optional] If you intend to send minimum stay requirements from PriceLabs, ensure that the **min-stay** in Beds24 is set to **1 or none** **under both sections** below:

  1. **SETTINGS → PROPERTIES → ROOMS → SETUP**
  2. **SETTINGS → PROPERTIES → ROOMS → OFFERS**

8. Navigate to [**Settings**](https://www.beds24.com/control2.php?pagetype=settings)** → **[**Apps & Integrations**](https://www.beds24.com/control2.php?pagetype=apps)** → **[**PriceLabs**](https://www.beds24.com/control2.php?pagetype=syncroniserpricelabsco) and copy your **Beds24 API Key**.

  1. If you access the same property through multiple Beds24 accounts, always use the API key from the account that owns the property.

## Step 2. Connecting Beds24 to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Beds24** from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfd444cdb8fa2101c5992c9955d3eaf92e2d579b85817b269982c587275be24caa57ff9416c3d7fbb5ffc299109e9c9e0?inline=true)

4. Enter your **Beds24 API Key** in the PriceLabs Key section and click "**Connect**" to pull your properties.
5. Once connected, your Beds24 listings will appear in your PriceLabs dashboard.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Beds24 account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements **will appear on the **Beds24 calendar.**

## Multi-Unit Properties

PriceLabs supports multi-unit properties in Beds24. There are two options to ensure the correct unit-level availability to use in [Portfolio Occupancy Adjustments](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments). See below:

### 1. Create a Multi-Unit Property in Beds24

1. Go to **Settings → Properties → Add New Property** and set the required number of rooms.
![image](https://help.pricelabs.co/galleryDocuments/edbsn85145ba5d9aee3c30767f8d280ca5364d26004ea7bd6e369dab23fe2c602045918aca2437d24f0c7cb7e279242762aed?inline=true)

2. Then, go to **Settings → Properties → Rooms → Setup** and assign the **correct number of units** to the property, to ensure prices successfully sync.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9b7c364c03369762596fbbdd645f223fc5e628c151eacefbc3983212cf3f78fbd05430988f75fee9099c87d8961c2725?inline=true)

### 2. Import Units as Separate Listings in PriceLabs

1. Each unit will be imported as an individual listing, and PriceLabs will sync prices separately.
2. You can **map listings together** for pricing parity and **assign them to a group** to use group-level portfolio occupancy rules.
![Info](https://static.zohocdn.com/zoho-desk-editor/static/images/info.png/)For details on the cost of syncing multi-unit listings, refer to the **[Multi-unit Charges section in the PriceLabs Billing guide](https://help.pricelabs.co/portal/en/kb/articles/billing#Multi-unit_Charges)**.
## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in Beds24 for a given property. A **default rate plan** is required for your Beds24 property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. Upon the first import of a property, we set the Daily Prices 1 as the default rate plan with Update Type as "Price and Restrictions". For all other Daily Prices, the Update Type will be set to 'None' by default. If you'd like to view prices for any other rate plan, simply change the default rate plan. 
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen
![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage** to the rate plans. There are 2 options under **'Update Type'**:

  - **Price and Restrictions**: Updates both the price and restrictions for the rate plan.
  - **None**: Skips the rate plan entirely.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.
![Info](https://static.zohocdn.com/zoho-desk-editor/static/images/info.png/)While Beds24 integration does not support Length of Stay (LOS) adjustments via PriceLabs, similar effects can be achieved by using the Rate Plan Offset Adjustment described above.
## Troubleshooting Common Issues

### Issue: Minimum Stay from PriceLabs Not Updating in Beds24
**Cause**: It may be due to a room-level minimum stay restriction in Beds24. If the minimum stay at the room level is higher than what PriceLabs is trying to push, Beds24 will not allow it to be undercut.
**Solution**: To enable PriceLabs to send lower minimum stays, follow these steps:
1. Navigate to SETTINGS > PROPERTIES > ROOMS > SETUP

2. Adjust the Min Stay setting as needed.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc9fb4a2ba4b20741351a79e35de2363c2990e78d3b09b654ec2573c4cbf31bea7a7effbdb2ea3652737c4f102b5b6a7a?inline=true)

### Note: If you prefer to manage minimum stay directly in Beds24 and only receive prices from PriceLabs, turn off the minimum stay setting for the listing in PriceLabs. Prices will continue to sync; only the minimum stay updates will stop.

### Booking.com Monthly View When Connected Through Beds24

When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Beds24 integration should run smoothly!
