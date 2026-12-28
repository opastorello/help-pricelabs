---
title: "How to Integrate PriceLabs with Talkguest"
permalink: "talkguest"
article_id: "388498000009796713"
source: "https://help.pricelabs.co/portal/en/kb/articles/talkguest"
category: "dynamic-pricing/integration/t-z"
updated: "2026-02-04"
created: "2020-04-06"
tags: "pms integration, talkguest, talk guest"
---

# How to Integrate PriceLabs with Talkguest

PriceLabs can send **daily rates** and **minimum stay requirements** to Talkguest for up to **365 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1.

Talkguest only supports a **1-year pricing calendar**, which cannot be extended.

## Step 1: Prepare Your Talkguest Account

1. Contact the Talkguest Support Team and request access to Dynamic Pricing
2. Once enabled, log in to your Talkguest account.

3. **[Optional]** Set your **check-in/check-out restrictions** at the **Category Level** in **Talkguest**. If these restrictions are not defined at the Category Level, they will be **removed** once you start syncing with **PriceLabs**.

Talkguest has 2 different levels of restrictions: 

- Per price restrictions
- Per rate restrictions 

When dynamic prices are active, price restrictions are disabled but you can still apply check-in/check-out restrictions at the rate level. If you face any issues with this, please reach out to Talkguest support for assistance.

4. Define rates and availability for at least one day in the next 365 days. To set nightly rates in **Talkguest**, follow these steps:
  1. Go to **Prices → Calendar**.
  2. Click on the calendar for the rental you want to update.
  3. In the modal dialog that appears, enter the **rate**, select the **date range** it will apply to, and configure any **additional options** as needed.
  4. Save your changes to apply the nightly rates.

5. Navigate to Settings → Dynamic Pricing → PriceLabs
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=khr62a53ce2f3b8f4411789c868cb5eaf67d1)

6. Enable the **PriceLabs integration** and choose which listings will use **PriceLabs rates**. You can:
  1. Select specific listings using the search bar, or

  2. Grant access to all rentals by choosing "Yes" under "Access to all rentals"

  3. Then click Save
**![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=khr62f3a285543b7d4dd4b536d7c44769bbd6)

**

7. **Click on PriceLabs then copy your API Key
****![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=khr628ecefdb13afd4736871941aaa6ba8855)**

## Step 2: Connecting Talkguest to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Talkguest **from the dropdown.

4. Enter your **Talkguest API Key **then click **Connect
![image](https://help.pricelabs.co/galleryDocuments/edbsneb2e717c2c457c453cf3b1a22ecd150cab119125e10462a78166b356efd8a8c7bbbe06664045a1e323601ed87940fa86?inline=true)

**
5. Once connected, your Talkguest listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Set your listing's bedroom count in PriceLabs. **Do this for all your HostPlatform listings.**

  1. Navigate to **Dynamic Pricing > **[**Manage Listings**](https://pricelabs.co/mappings)

  2. Look for your listing with the unavailable bedroom count and click the pencil (![image](https://help.pricelabs.co/galleryDocuments/edbsn5edaba8b959b898d33794e464ae1fb81535f4ded6968e765dd5a6e24a0b9417d4c34204ef192fd9a4a59b2e6770be901?inline=true)) icon under the **BR Count** column

  3. Select the correct number of bedrooms, then click the check (![image](https://help.pricelabs.co/galleryDocuments/edbsnfce4096d4eb01f09ba9bc56de72834c62e97ef49262c263233c38334c6f290b58d05e28d084f98884d6dbee77faf7d66?inline=true)) button
![image](https://help.pricelabs.co/galleryDocuments/edbsne56e7557a0aeece51d672c77609c583d054ea58aa8921e43126a4cc68dbd543057f9086c69c92fed799bbb4cb71daa38?inline=true)

3. Review your pricing and settings in PriceLabs.
4. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
5. Check your Talkguest account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirement** will appear on your **Talkguest rates calendar** as shown below:
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=khr62525ea3bdc00140309e18a6977da0a5f7)

## Additional Setup Options/Features Supported

### Updating Your Property Address in Talkguest

1. Navigate to **Settings ****→ ****Property and Rentals
![image](https://help.pricelabs.co/galleryDocuments/edbsn4675e04eb0e5bb2cfdfd2d9adce5b4add6d6e7aadc69a76bc320702b25b5ef2cc6be5823f2235595f39b9c8de3f12c6c?inline=true)

**
2. Choose the property you want to update then edit the **address details** as needed.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4675e04eb0e5bb2cfdfd2d9adce5b4adba93869eeacabcf395b6ee5582169807b7a2053f6dca3e5aa56c47de6390bbe8?inline=true)
![image](https://help.pricelabs.co/galleryDocuments/edbsn14917ed9bb3feb02dabf48609e0bd0cae11a0e00ecf27bb1eae7eb349768c017c42e07cd34fe2b6abd50a4efbeff5d8d?inline=true)

3. Save your changes.

4. Access PriceLabs and reconnect your Talkguest account to import the updated location data.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Talkguest
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the monthly calendar view in Booking.com becomes unavailable. Users will only be able to access the list view and yearly view of the calendar. This is expected behavior on Booking.com’s side and applies universally to listings integrated via API. [More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.).

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
### New Listings Not Added When Reconnecting the Talkguest Account
If you adding new units later on, the API key may need to be regenerated. If you reconnect the your Talkguest Account but the new listings are not added, please follow the steps below.

1. Go to Settings → Dynamic Pricing → PriceLabs → Actions (in the top-right corner of the page) → Delete

2. And then, create a new integration by following the [initial setup steps](https://help.pricelabs.co/portal/en/kb/articles/talkguest#Step_1_Prepare_Your_Talkguest_Account).

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Talkguest integration should run smoothly!
