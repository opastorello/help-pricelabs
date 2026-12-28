---
title: "How to Integrate PriceLabs with SuperControl"
permalink: "supercontrol"
article_id: "388498000006733155"
source: "https://help.pricelabs.co/portal/en/kb/articles/supercontrol"
category: "dynamic-pricing/integration/n-s"
updated: "2025-12-19"
created: "2019-10-24"
tags: "pms integration, super control, supercontrol"
---

# How to Integrate PriceLabs with SuperControl

PriceLabs can send **daily ****rates**, **minimum stay requirements**, **check-in/check-out restrictions,** and **length of stay pricing adjustment** to SuperControl for up to **720 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your SuperControl Account

1. Log in to your SuperControl account.

2. Navigate to **Integrations → Price Optimisation → PriceLabs**

![image](https://help.pricelabs.co/galleryDocuments/edbsn0ef70cca1cab46d8c31eb669edfb8f51926b9c237767532bcc4d582c67c66f2c6e9cef385455b0f1975a2ed006223fcb?inline=true)

3. Set initial prices for all properties tagged as "**Cannot enable with no prices**"

![image](https://help.pricelabs.co/galleryDocuments/edbsnc604ec205bdfdd4ff9dd6a836ba0ea3cf4b6d328d231679134f3486b27133217802aabacfe5b723fbd9ff6575be1cef3?inline=true)

  1. Click on the Property

  2. Navigate to Price Planner and click on the Prices row

![image](https://help.pricelabs.co/galleryDocuments/edbsn19a7228ed4fbcd90d5cb6f0a985a8a8bf16194a6c6872611bbba520c33af4a9b2b8e1dce534b705a1f13a073ddb8059e?inline=true)

  3. Set prices on the pop-up

![image](https://help.pricelabs.co/galleryDocuments/edbsn16eff4a60d24fd3ee97b492eb9f3c802063c6b64412bc5222cb60b203f23e9eedc8baf15d502f2eadf92069cfa98008d?inline=true)

  4. Repeat steps for all properties tagged as "**Cannot enable with no prices**"

4. Head back to **Integrations → Price Optimisation → PriceLabs **and click **Enable **for all properties you wish to import to PriceLabs

![image](https://help.pricelabs.co/galleryDocuments/edbsn8bf1e2076175501e5b60cc4bafbb085293251b363dad77aebccde751de0b9d6704d92f1d69e4fbad2f5cb9bda293b15e?inline=true)

5. Copy your API key

![image](https://help.pricelabs.co/galleryDocuments/edbsnc604ec205bdfdd4ff9dd6a836ba0ea3c9159c6bac1a674bd540f90f0e64c3fcefe1fc17f819b4a8948ea0ee4e0cfaafe?inline=true)

## Step 2: Connecting SuperControl to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **SuperControl **from the dropdown.

4. Enter your **SuperControl API Key** then click **Connect

![image](https://help.pricelabs.co/galleryDocuments/edbsnb0a258df034c139cf92dc103114d8d16d7a35398504034de023717c703892a8a63f8f83dfa21f2199b2acb5c3947c771?inline=true)

**
5. Once connected, your SuperControl listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your SuperControl account to verify updates

## Additional Setup Options/Features Supported

### Setting Discounts in SuperControl

PriceLabs only sends **daily prices** and **minimum stay settings** to **SuperControl**. If you’d like to apply **weekly discounts** or **extra person fees**, you can set those **directly in SuperControl**. These discounts will be applied **on top of your PriceLabs rates**. Click below to learn how to set them up in SuperControl.

1. [Weekly and monthly discounts
](http://help.supercontrol.co.uk/m/using-supercontrol/l/738749-how-do-i-add-discounts-to-a-property)
2. [Extra guest fees
](http://help.supercontrol.co.uk/m/using-supercontrol/l/631631-how-do-i-add-my-options-extras)
3. [Low Occupancy Discounts
](http://help.supercontrol.co.uk/m/using-supercontrol/l/738749-how-do-i-add-discounts-to-a-property)

## Troubleshooting Common Issues

### PriceLabs Rates Not Appearing in SuperControl 

There are **two settings in SuperControl** that can override your **PriceLabs rates**:

1. **Minimum Price - **If **PriceLabs sends a daily rate** that is **lower than the minimum price** set in SuperControl, SuperControl will **automatically adjust the rate to the set minimum**.
  1. Navigate to **Properties → Edit → Select Property → Price Planner**
  2. Update your **SuperControl minimum price** to match your **PriceLabs minimum**

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=m9jm614a1ca3264a742c687cebbcb52ccd55c)

  3. Save your changes

2. **Special Price - **If a **Special Price** is applied to a date, **PriceLabs rates will be ignored** for that day.

  1. Navigate to **Properties → Edit → Select Property → Price Planner**
  2. The **last line of the rate tape in SuperControl** displays **Special Prices**. Dates with a Special Price assigned are marked with a **small square**, as shown below.

![image](https://help.pricelabs.co/galleryDocuments/edbsn0dc5b9f54ef4a5a937a37c52deec5d67002102bd357d05b69cf09b0cc061c9d28bd1f704e575397c4b15aeb0aca2e16b?inline=true)

  3. Click on the date or box to view or edit the special price.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8163c3c0e27e73d3d3fabcc888a5a26215c5b5cf35ad8e91c5f4406e7aa787e03439996e7a91d472af388230faa7a521?inline=true)

### Booking.com Monthly View When Connected Through SuperControl
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. [More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.).

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-SuperControl integration should run smoothly!
