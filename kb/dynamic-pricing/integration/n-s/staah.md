---
title: "How to Integrate PriceLabs with STAAH"
permalink: "staah"
article_id: "388498000039481624"
source: "https://help.pricelabs.co/portal/en/kb/articles/staah"
category: "dynamic-pricing/integration/n-s"
updated: "2026-07-01"
created: "2021-07-09"
tags: "staah, stah"
---

# How to Integrate PriceLabs with STAAH

PriceLabs can send **daily ****rates**, **minimum stay requirements, and** **check-in/check-out restrictions** to STAAH for up to **one year** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

1. If a new room is imported into PriceLabs and rates are synced to Staah but do not appear on the Staah calendar, please contact Staah support and request them to perform an RMS sync for PriceLabs.

2. If you are not migrated to Version 2 RMS, you may face issues while importing the properties in the PriceLabs dashboard. In such a case, you need to contact [support@staah.com](mailto:support@staah.com) to migrate the properties. 

3. **Linked rooms** in STAAH are virtual rooms and hence they will not be imported in PriceLabs. Reach out to STAAH to setup revenue control matrix for Linked rooms to derive the rates of such rooms on the basis of Parent rates.

## Step 1: Prepare Your STAAH Account

1. Contact STAAH Support at [support@staah.com](mailto:support@staah.com) to enable both **Metachannel and RMS connection** to PriceLabs. This is the most important step without which the property and rate import will not work in PriceLabs.

2. Subsequently, request for your **Property ID and Max ID **from STAAH.

3. Once you receive your **Property ID and Max ID**, log in to your STAAH account.
4. Create a new **Rate Plan/ Rate Code**.
  1. Go to **Property Settings** ( by Clicking on 3 lines on top right of the dashboard) → Select **Rate Code**![image](https://help.pricelabs.co/galleryDocuments/edbsn78d335fb5420f48dcfc1abc7b54081994354ff0b8a2d4748203cfbbc3a96b5e981840fd6c253eadce69847794f9ead4e?inline=true)
  2. Create a new rate plan alled "**PriceLabs**" by clicking on the **(+) icon** and selecting **"Add Rate Code"** option shown below. This would be considered as the **Master Rate Plan**. ![image](https://help.pricelabs.co/galleryDocuments/edbsn8f2f984bbf27907b1aaa7231c8dbda0ee0dd13fb797f4d683839c0878ef5ddcaf9045bf7450b32ef5981266e8acf9334?inline=true)![image](https://help.pricelabs.co/galleryDocuments/edbsnfca98672e48741666b0a4f0955ddcdd6ae9dfeb790828440213da32075c6aea867a33ba602eb96cbc2fe94bd6cabe0ba?inline=true)![image](https://help.pricelabs.co/galleryDocuments/edbsn9ed54352c1efb008aadf1534f269069f60cd16a101c8bac93f7ecf7f0d0b8e238f8d88f7c0e30107ec83c32b3d6e0fa0?inline=true)
PriceLabs will send pricing and settings to this Master Rate Plan. If you’re unable to create a Master Rate Plan, please contact [support@staah.com](mailto:support@staah.com) to enable this feature on your account.

## Step 2: Connecting Staah to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **STAAH **from the dropdown.

4. Enter your **STAAH ****Property ID** in the Property ID field then click **Connect

![image](https://help.pricelabs.co/galleryDocuments/edbsn95705d548426aba65a0ff27086b3b005ba443a2d39a7ebe04ccb7f37343c8f8e0a1f230c40e7a2ee2dd8027737e9094a?inline=true)

**
5. Once connected, your STAAH listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your STAAH account to verify updates

## Additional Setup Options/Features Supported

### Use PriceLabs Rates for Other Rate Plans

If you have multiple rate plans in STAAH and want them to follow the rates from your **PriceLabs Master Rate Plan**, you can map them as **child rate plans**. This setup lets child plans automatically derive pricing from the Master plan.

You can also apply **rate formulas** to adjust the pricing for each child plan. For example:

1. **Standard** = 1.1 (10% premium)

1. **Bed and Breakfast** = 1.2 (20% premium)

1. **Non-Refundable** = 0.9 (10% discount)

These formulas will adjust the rates pushed to the "PriceLabs" Master Rate Plan accordingly.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through STAAH
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-STAAH integration should run smoothly!
