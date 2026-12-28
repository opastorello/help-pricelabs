---
title: "How to Integrate PriceLabs with Smoobu"
permalink: "smoobu"
article_id: "388498000006733057"
source: "https://help.pricelabs.co/portal/en/kb/articles/smoobu"
category: "dynamic-pricing/integration/n-s"
updated: "2026-11-17"
created: "2019-07-16"
tags: "pms integration, location error, smoobu, lat long"
---

# How to Integrate PriceLabs with Smoobu

PriceLabs can send **daily rates **and** minimum stay requirements** to Smoobu for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

Because Smoobu does not have a direct and complete integration with Vrbo and it can just update the availability but not the prices, you can [import your VRBO listing](https://help.pricelabs.co/portal/en/kb/articles/vrbo) and [map it with the Smoobu listing](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings).

## Step 1: Prepare Your Smoobu Account

1. Log in to your Smoobu account.

2. Set up your **currency **in Settings / Booking System.

  1. Open **Configuration > Booking Engine** and select the **Booking System Settings** tab. At the top of that tab, above Payment Methods, open the **Currency** dropdown. 

3. Access the [**Smoobu Pricing tab**](https://login.smoobu.com/en/settings/prices/calendar) then set a **base price** for the **next 365 days** on the **Standard Price** row, for all properties you wish to import to PriceLabs

4. Open your Calendar Availability in Smoobu for the **next 365 days**, for all properties you wish to import to PriceLabs
5. Set up your property details

  1. Navigate to Marketplace → PriceLabs

  2. Scroll down to locate Property Details

  3. Add the **Address (including Coordinates), Rooms and beds, **and **Amenities** for all properties you wish to import to PriceLabs
![image](https://help.pricelabs.co/galleryDocuments/edbsna74d18acf682b4a22ebcc1b5cf679c8d8571d81cdd1bc61e254a9ff0e2e5c45c130789ef7c222241e3a1a0d5bea1981d?inline=true)

6. Using Google maps, find out the exact Latitude and Longitude you wish to display, then paste into Smoobu for an exact location pin.

7. If the Coordinates field is not available in the Property Details, navigate to **Configuration **→ **Website Builder** → **Accommodations **→ **Details & Photos** → **Address**, or access this page: [https://login.smoobu.com/en/website-external/apartment/
![image](https://help.pricelabs.co/galleryDocuments/edbsnda7c83b25073d1b7c5b2c1a3d971a67f56473296199bb08f99c95f0a91fce0099cb0dcfc9430f97f0b16348900160296?inline=true)
](https://login.smoobu.com/en/website-external/apartment/)
8. Navigate to **Marketplace **→ **PriceLabs **→ click **connect **and then copy your **API Key**.

## Step 2: Connecting Smoobu to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Smoobu **" from the dropdown.

4. Enter your **Smoobu API Key** then click **Connect

![image](https://help.pricelabs.co/galleryDocuments/edbsn246def38a0f094f20b75ea7b72a227d5500f2f0ec047859822a2e748ca93d40af91dd802ae42ada10863619f4fb43e83?inline=true)

**
5. Once connected, your Smoobu listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Search And Stay account to verify updates

## Troubleshooting Common Issues

### Availability and Pricing Errors in Smoobu

To ensure PriceLabs can successfully sync prices to your listing, **Smoobu must display at least one year of future pricing and availability**. If you receive an error from PriceLabs indicating missing pricing or availability, please:

1.

Check your Smoobu calendar to make sure the **Standard Price** row (not just the portal-adjusted rows) has rates entered.

2.

Ensure both the **pricing** and **stay requirements** are filled in for each date.

![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsn27b95b6bd7a7215440ca1b42d834bee5f6915f6e07ff656de386ccb6175ad27260279013abb27a05e462121b0e91d598?inline=true)

Once everything is set, return to PriceLabs and click **“Save & Refresh”** on your Pricing Calendar. If your listing already includes this information and the error persists, please submit a support ticket so we can assist you further.

### Booking.com Monthly View When Connected Through Smoobu
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Smoobu integration should run smoothly!
