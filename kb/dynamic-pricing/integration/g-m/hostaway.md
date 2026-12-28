---
title: "How to Integrate PriceLabs with Hostaway"
permalink: "hostaway"
article_id: "388498000006733089"
source: "https://help.pricelabs.co/portal/en/kb/articles/hostaway"
category: "dynamic-pricing/integration/g-m"
updated: "2026-11-10"
created: "2019-08-01"
tags: "pms integration, hostaway"
---

# How to Integrate PriceLabs with Hostaway

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/****check-out**** restrictions** to Hostaway for up to **54****0 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

Before proceeding with the integration, keep the following in mind:

1.

If a reservation already exists on a specific day, **check-in and check-out restrictions cannot be changed** in **PriceLabs** or **Hostaway** due to system limitations. To avoid issues, update restrictions **before** bookings are made.

## Step 1: Prepare Your Hostaway Account

1. Log in to your Hostaway account.

2. Set **Initial Prices**

  1. Navigate to Dynamic Pricing

  2. Select the listing and click on the pencil under the Edit column

  3. Select Manual base price and enter an amount on the Base Price field, then click **Save**.

![Screenshot 2024-09-13 at 12.51.14.png](https://support.hostaway.com/hc/article_attachments/29185326385435)

3. Navigate to [**Settings** **→** ](https://dashboard.hostaway.com/settings/hostaway-api)**[Hostaway API](https://dashboard.hostaway.com/settings/hostaway-api) **then click the "**Create" **button

![image](https://help.pricelabs.co/galleryDocuments/edbsn71b63dd55d35ddbd76872460b239fd10c6f6c28c026a2ed4292fa7b477ef5d5ae8bf268ac086388435eeb90fc222fe02?inline=true)

4. On the **Create public API secret key** pop-up window:

  1. **Enter a name** for your API

  2. Choose **PriceLabs **from the Partner dropdown
**
![image](https://help.pricelabs.co/galleryDocuments/edbsnf373956caccc622ef6839fdfcd1c20c13da80c95e86ec1f2c9bde90956b6f491bf32b18059f1fd7aca8cbe5a32a6c325?inline=true)**

5. A pop-up window will appear displaying your Account ID and the API Key. Copy these to use in PriceLabs.

![image](https://support.hostaway.com/hc/article_attachments/26742802092571)

## Step 2: Connecting Hostaway to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Hostaway **from the dropdown.

4. Enter your Account ID and the API Key on their respective fields

  1. [Optional] Tick the box to "**Import Hostaway Tags**" if you want to import Hostaway tags for your listings into PriceLabs 

![image](https://help.pricelabs.co/galleryDocuments/edbsn996cb0b76fdbe694a92f666a33bbf18795bdc168b2da3c66e68f42feee39c239778fa4611f2621a8474366d7ab36089c?inline=true)

5. Click **Connect**

6. Once connected, your Hostaway listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Hostaway account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements** will appear on the **Hostaway Calendar** under the **Monthly view** as shown below.

  2. To reflect the minimum stay requirements, make sure to **add "Minimum Stay" to the Show section**

![image](https://help.pricelabs.co/galleryDocuments/edbsn842d962cce7267be1f2b722b559478f4596e803e79379eb1f07fc6547eb63ac092a8279803b1afb23e2051fca16c8f5a?inline=true)

## Updating Your Hostaway Listings

To update listing information in **PriceLabs**, make changes in **Hostaway first**, then reconnect your account for the updates to take effect. This applies to changes such as the **listing name, address, or number of bedrooms**.

If you add new listings in **Hostaway**, you must reconnect your account in PriceLabs:

1. Click **"Add/Reconnect Your Listings"** in PriceLabs.
2. Select **"Reconnect Existing Account"** to refresh the connection **without re-entering your API key**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8c729aa3c0bc58f2440d47d06d6b2e36058e180928a2fd26b9a5783e69f5c9c1facadef81f620d574e8136f11dcd2788?inline=true)

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Hostaway
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Hostaway integration should run smoothly!
