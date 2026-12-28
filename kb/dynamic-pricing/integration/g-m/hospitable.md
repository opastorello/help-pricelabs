---
title: "How to Integrate PriceLabs with Hospitable"
permalink: "hospitable"
article_id: "388498000006791328"
source: "https://help.pricelabs.co/portal/en/kb/articles/hospitable"
category: "dynamic-pricing/integration/g-m"
updated: "2025-08-05"
created: "2020-02-12"
tags: "lat-long, pms integration, markup, oops, hospitable, smartbnb, deleted from hospitable"
---

# How to Integrate PriceLabs with Hospitable

When actively syncing, PriceLabs can send **rates and minimum stay requirements** (including **check-in and check-out restrictions**) to **Hospitable listings** for up to **540 days**.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Before You Start**

Before integrating Hospitable with PriceLabs, ensure that you **disable Airbnb's Smart Pricing.
**

1. If **Smart Pricing** is enabled on **Airbnb**, PriceLabs rates will **not** appear on your listing(s).

2. Turn off **Smart Pricing** for all your Airbnb listings before proceeding.

## **Step 1: Prepare Your Listings in Hospitable **

- Set up a **base rate** for **each listing** for up to the **next 365 days** to ensure you can access your listings in PriceLabs after import. Set a high amount to prevent receiving bookings at low rates, we will overwrite this on the first sync.
- A **markup** must be set for each **distribution channel** (Airbnb, Vrbo, etc.) to ensure a successful sync.

  - You can enter a **zero, positive, or negative** adjustment depending on how you want to differentiate pricing across channels.
  - To set markups:
    1. Go to **Settings** → **Preferences
![image](https://help.pricelabs.co/galleryDocuments/edbsn31dd2b3700a4bf4f73a2a2c9c9f3990765d41b16ed042c3fe2163b91e60be6e3f03d7ba11af3c8e549944d5e393de0e7?inline=true)
**
    2. Click on **Properties**
    3. Enter a **markup value** for each channel.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2cc52adc3857d82dd4a702433cfc7d229252dc9fd3bde1b98487748c4a845a78672c7c03f463ee5e7419fbb0e7533934?inline=true)

Once these steps are completed, proceed with the integration process below.

## **Step 2: Import Your Listings to PriceLabs**

1. Log in to your **PriceLabs** account.
2. Click **"Add Your Listings"** or **"Add/Reconnect Listings"** from the **Pricing Dashboard**.
3. Navigate to the **PMS/Channel Manager** tab.
4. Search for **Hospitable** from the dropdown.
5. Click **"Connect with Hospitable"**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf560bf14a623d7dc498de49b4de2efa5fb73ce71fc66668684ef25212301b6072d7caf34fd300eaa291e97f57c9b1f95?inline=true)

6. You will be redirected to **Hospitable**
  1. If you are not already logged in, you will be asked to log in to you Hospitable account.

  2. Otherwise, you simply need to authorize **PriceLabs** to access your Hospitable account. Click **"Authorize PriceLabs"** to complete the connection.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc89bc68e9205fd8b9aab4a435de1d8719778db378ffa0fa6020bc8559c6841e35ce7e64623f14751b68acd55e37e1d3b?inline=true)

7. Once connected, your Hospitable listings will appear in your PriceLabs dashboard.

## Step 3: Turning Off Hospitable Inbuilt Dynamic Pricing

1. On the Hospitable calendar, check the top right corner to see if Dynamic Pricing is enabled on Hospitable.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf631a25f6d040bc06b7c7fb2f3afc0392071ac72729d395940a86323541460b6fc878ad4ed44a825923f54db9b36be77?inline=true)
2. Click on Dynamic Pricing and then turn it off.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7724a118f500dacfefd30d81329595787213cfa1b8a8f23646b30c4b989445785c80d947b7091542d850a996ab4cc638?inline=true)
This ensures that the Hospitable's inbuilt Dynamic Pricing will not override the prices sent from PriceLabs.
## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Hospitable account to verify updates

## **Troubleshooting Common Issues**
**Issue: **Unable to Get Listing Details from Hospitable
![image](https://help.pricelabs.co/galleryDocuments/edbsna487fca18e9a230ae6f60ffd51968e03bbc6ec413089035b4ee40ad6db367680990b2b19f2f3774921adab6e08d63444?inline=true)**Cause:** This may be due to recent property setting changes in Hospitable, which generate a new **property ID**.
**Solution:
**
1. Reimport the updated property ID by clicking **"Add Your Listings"** in PriceLabs.
2. Select **Hospitable** from the PMS/Channel Manager dropdown.
3. Click **"Connect with Hospitable"** to retrieve the latest listings.
4. Delete the older listing from PriceLabs by following [**How to delete listings from PriceLabs?**](https://help.pricelabs.co/portal/en/kb/articles/remove-listing)
****Issue: ****Missing Markup in Hospitable
**Cause:** Hospitable **requires** a markup to be set for **each channel** before syncing rates. If missing, you will receive an error.
**Solution:
**
1. Log in to **Hospitable**.
2. Navigate to **Properties** → **Settings**.
3. Enter a **markup value** for each distribution channel (Airbnb, Vrbo, etc.).
For more information, head back up to Step 1.
**Issue: **Location (Lat/Long) Errors in Hospitable Listings
**Cause:** If your **Hospitable listings** show **location errors** in PriceLabs, it may be due to a missing **latitude/longitude** for your **Vrbo/HomeAway listing**.
**Solution:
**
1. Create a **dummy reservation** in **HomeAway/Vrbo**:
  - Go to **Calendars** → **Reservation** → Enter details for an imaginary stay.

2. Sync your listing with **Hospitable**.
3. Reimport your **Hospitable listing** into **PriceLabs** by clicking **"Add Your Listings"**.
4. Once updated, you can delete the **dummy reservation** from **HomeAway/Vrbo**.

### Booking.com Monthly View When Connected Through Hospitable
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

For multiple listings, repeat this process for each affected listing.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Hospitable integration should run smoothly!
