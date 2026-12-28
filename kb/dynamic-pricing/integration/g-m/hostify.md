---
title: "How to Integrate PriceLabs with Hostify"
permalink: "hostify"
article_id: "388498000006733189"
source: "https://help.pricelabs.co/portal/en/kb/articles/hostify"
category: "dynamic-pricing/integration/g-m"
updated: "2026-12-19"
created: "2019-12-17"
tags: "pms integration, hostify"
---

# How to Integrate PriceLabs with Hostify

PriceLabs can send **daily rates, minimum stay requirements, check-in/check-out restrictions, weekly/monthly discounts**,** **and **Length of Stay Pricing** to Hostify listings for dates up to **720 days** in advance.
## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Hostify Account

1. Log in to your Hostify account.

2. Navigate to the side panel and click **More →** **Apps
**![image](https://help.pricelabs.co/galleryDocuments/edbsnb364d3995904a3d81ab0d47e59a19820e6969a9a88df1b2a9a896fa60a85d4bba35b339063ac2aeac107b39b7f5f8538?inline=true)

3. Select **Revenue & Accounting**, then click on **PriceLabs**![image](https://help.pricelabs.co/galleryDocuments/edbsnd86bbae354e941f0cf7f191801b40da1ba91d7021beb5d0e0869cbc28de84e0a83db831a37849bb47244761642d83954?inline=true)

4. Click **Create scoped keys**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8b2cca57973406eaf265e5a76b209cfcdf4543894802ecf5933dea30d4613a14173d410f6e5793d8e08936d5a9da0dde?inline=true)
5. Tick **Calendar Write** and then **Create key**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn589774694ae55a93a369b3da9f1e99ec0facac0d8825e891dbfd7c58f01228dce79ff0cdf678453cd21d2aeb9a3f1f86?inline=true)
6. Copy the API Key.
![image](https://help.pricelabs.co/galleryDocuments/edbsncd1abb265833e204680086a9542775016181e7e1820c37300f6769c2ea8bae5134cd4c1f0fd5b1cb98ef6f0208b7e6f8?inline=true)![image](https://help.pricelabs.co/galleryDocuments/edbsn956e60d2024beaf60e90496de6a825f92332d04c81908c148f762d02387ad90620bfb91e48e68f2e9a7228c623b25486?inline=true)

## Step 2: Connecting Hostify to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Hostify **from the dropdown.

4. Enter your **Hostify API Key** on the **API Key field** then click **Connect
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn010dab576fe4556ad75ce4c87405428f981ad22ab76b3c1fb19b9be5d40ecd1d4288b28da227cb21539317fdd76b3dd3?inline=true)

5. Once connected, your Hostify listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

  1. It can take **up to 4 hours** after a successful sync from PriceLabs to fully reflect rates and minimum stay requirements on your Hostify calendar.

4. Check your Hostify account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements** will appear in Hostify as shown below:

**MultiCalendar**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=fccgvd912dcd02e714690b2266110ddca11b0)

**Listing Calendar**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=fccgv14624e5633c247fcb07c044a49a6df3a)

## Additional Setting: Length of Stay Pricing

If you configure Length of Stay pricing in PriceLabs but do not update your pricing model to Length of Stay in Hostify, then Hostify will ignore all Length of Stay pricing sent by PriceLabs.
To ensure Length of Stay prices sync correctly:

1. Go to Settings → Pricing in your Hostify account
2. Switch the listing’s pricing model to LoS Pricing

![image](https://help.pricelabs.co/galleryDocuments/edbsnfe3eee3ea9a5cecab8454a1604c09b916963070c6a658e161a3488ba4275063505376cc72c8754ffd98c9f867eb6507a?inline=true)
Once updated, Length of Stay prices from PriceLabs will sync automatically during the next scheduled update or when you click Sync Now.
 **Important Notes**

1. Hostify only accepts updates to LoS premium and discount percentages.
  1. Min Price and Max Price cannot be pushed from PriceLabs.

2. When LoS is enabled for Hostify:
  1. Weekly and monthly discounts set in PriceLabs will not be pushed.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Hostify
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Hostify integration should run smoothly!
