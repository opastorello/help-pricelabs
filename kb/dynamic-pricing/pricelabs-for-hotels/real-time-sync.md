---
title: "Booking Surge Protection"
permalink: "real-time-sync"
article_id: "388498000399179746"
source: "https://help.pricelabs.co/portal/en/kb/articles/real-time-sync"
category: "dynamic-pricing/pricelabs-for-hotels"
updated: "2026-12-15"
created: "2025-10-14"
---

# Booking Surge Protection

![Notes](https://static.zohocdn.com/zoho-desk-editor/static/images/file.png/)Real-Time Sync is now called **Booking Surge Protection**. If your account still shows the old names, you’ll be moved to the new experience soon. Nothing changes in how your sync works in the meantime.

Booking Surge Protection is a paid add-on feature that allows PriceLabs to recalculate and sync your prices immediately whenever certain trigger events occur (such as new reservations, cancellations, booking date changes, booking duration changes, or room blocks). This enables up to 24 automatic syncs per day for supported PMS connections.
It is intended for** hotels, aparthotels, and multi-unit properties** operating in markets, where a higher frequency of pricing updates are needed beyond the standard daily update.

## Before You Start

There are a few important points to know before enabling Booking Surge Protection:

1. This feature requires your **PMS to support booking webhooks**. If your PMS does not support webhooks, the Booking Surge Protection option will be hidden from your account. To see if this feature is available to you, please see: [**Availability**](https://help.pricelabs.co/portal/en/kb/articles/real-time-sync#Webhook_Integration__Occupancy-Based_Adjustments_OBA_POBA__MROBA:~:text=in%20real%20time.-,List%20of%20Eligible%20PMS,-airbnb).
2. It is a paid add-on that costs USD 1 per syncing unit/month. 

3. Booking Surge Protection will only be available for listings where sync toggle is ON.

4. The default sync interval for all accounts remains **daily (once per night)** unless Booking Surge Protection is activated.
5. Booking Surge Protection triggers automatic pricing updates when new booking data is received through the PMS webhook — no manual action required.

## Summary of Benefits

1. This feature keeps your pricing aligned with the latest bookings and cancellations.
2. Reduces lag between market events and pricing response.
3. Automates manual tasks, freeing up time for strategic decisions.
4. Helps capture last-minute demand surges.

## Pricing

1. Paid add-on (USD 1 per unit/month)

## Location & Setup

You can configure Booking Surge Protection from **Account Settings → [Sync Settings](https://app.pricelabs.co/account_settings?tab=sync)**.

### Sync Option

PriceLabs offers two complementary synchronization options:

1. **Specify Your Own Time** – Schedule custom sync times across all listings at the account level.

  1. For more details on this, please see: [Scheduling When Your Listing Syncs (Timed Sync)](https://help.pricelabs.co/portal/en/kb/articles/timed-sync#Benefits_of_Advanced_Sync_Scheduling)

2. **Booking Surge Protection** – Instantly update prices whenever booking webhooks are received.![image](https://help.pricelabs.co/galleryDocuments/edbsn2342b5c1fc4a6283c894c5b2f42fd6571a1829521d6dce53ae1d094969a2822701492e1ccba7e1bc7adc2ecf1b0aa756?inline=true)
These options can be used together to ensure continuous coverage.

## Enabling Booking Surge Protection
When enabling Booking Surge Protection, you can choose how broadly to apply it:

### 1. All Listings

Activate Booking Surge Protection for every listing or room type in your account.

### 2. Specific Listings

1. Use the **dropdown multi-select** to choose which listings should have Booking Surge Protection enabled.
2. A **search field** lets you find listings by name, ID, or property (for hotels).
3. You can also check **“Select All”** to apply to all listings.

### 3. By Group

1. Enable Booking Surge Protection for entire **groups** of listings.
2. Use the multi-select dropdown to choose which groups to include.
3. You can also check **“Select All”** or search by group name.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1544c83be328d2d7d688e0d59d1642f17baffd21d3bd95f4af3b87e0779e094df77fb5083632c6af3f62e2c930275c7e?inline=true)

## Disabling Booking Surge Protection

When turning off Booking Surge Protection:

1. A **confirmation message** appears to ensure you understand the change:
 *“Disabling Booking Surge Protection will revert your listings to standard sync intervals.”*
2. Select **“Confirm Downgrade to Default Sync”** to proceed.
3. Once confirmed, your account reverts to your **standard hourly schedule** or any **custom sync times** you’ve set.

## Sync Frequency & Trigger Events

With Booking Surge Protection enabled, a synchronization is scheduled whenever your PMS sends one of the following webhook events:

1. A **new reservation** is created
2. A **reservation is cancelled**
3. **Stay dates are modified** (extended, shortened, or shifted)
4. **Room type changes** (e.g., from King to Queen)
5. **Rooms are blocked** for maintenance or group use

Booking Surge Protection ensures that price updates are performed at most once every 60 minutes, provided that at least one of the above events occurred within that time frame.

If no trigger event occurs during a 60-minute window, no synchronization is performed.
## Webhook Integration & Occupancy-Based Adjustments (OBA, POBA & MROBA)

When Booking Surge Protection is turned ON:

1. PriceLabs receives booking notifications instantly through webhooks.
2. Occupancy is recalculated.
3. **Dynamic price adjustments** occur based on your Occupancy-Based Adjustments (OBA), Portfolio Occupancy-Based Adjustments (POBA) or Multi-Room Occupancy-Based Adjustments (MROBA) settings.
4. Updated recommended prices are then pushed back to your PMS in real time.

### List of Eligible PMS

1. Airbnb
2. Apaleo
3. BookingSync (Smily)
4. Chrous
5. Cloudbeds
6. Guesty
7. Hospitable (Smartbnb)
8. Hostaway
9. Hostify
10. iGMS
11. Lodgify
12. MisterBooking
13. Octorate
14. OwnerRez
15. Rentals United
16. RMS Cloud
17. RoomRaccoon
18. Smoobu
19. Staah
20. Stays
21. Uplisting
22. Woodoo

## Portfolio Momentum

From 21 December 2026, listings with Booking Surge Protection also get Portfolio Momentum, an adjustment within Demand Factor that adds an extra layer of responsiveness by tracking your real-time booking pace across similar listings in your portfolio. [Learn how Portfolio Momentum works](https://help.pricelabs.co/portal/en/kb/articles/portfolio-momentum).
