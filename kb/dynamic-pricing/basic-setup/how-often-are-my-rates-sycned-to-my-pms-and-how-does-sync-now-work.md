---
title: "How Often Are Rates Synced & How to Sync Listings?"
permalink: "how-often-are-my-rates-sycned-to-my-pms-and-how-does-sync-now-work"
article_id: "388498000006733251"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-often-are-my-rates-sycned-to-my-pms-and-how-does-sync-now-work"
category: "dynamic-pricing/basic-setup"
updated: "2026-06-24"
created: "2019-12-20"
tags: "sync now, overnight, sync prices"
---

# How Often Are Rates Synced & How to Sync Listings?

When you import your listings into PriceLabs, you have time to set them up and adjust settings before syncing. The prices you see in PriceLabs **will not** automatically apply to your listings until you enable syncing.

This article covers how to start syncing and other key details you need to know.

## When Will My Listings Start to Sync?

Your prices in PriceLabs will only be pushed to your **OTA/PMS** once you switch on the **Enable Price Sync** toggle.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e35968f9537d7d05c3bc251614aed15413a460f7325a49e5fd66af8fc8f3c8835ce18d70bf820a74ee8129c66d1494a?inline=true)

**Note:**

- If this toggle is **off**, your OTA/PMS prices will remain unchanged.

- Turn this toggle **on** only after you’ve finished setting up your listings and reviewing your prices.

## How Often Are My Rates Synced?

### Automatic Sync

Once the **Enable Price Sync** toggle is turned on, PriceLabs syncs rates **once per night**:

- **23:00/0:00 – 12:00/13:00 GMT **(*depending on daylight savings time*)

### **Manually Syncing Prices**

If you just added a listing and want to sync immediately instead of waiting overnight:

1. Click **"Review Prices"** to open the listing calendar.

2. Click **"Sync Now"** to push updates immediately.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc38c52e8704cad71761c35e63e4115de5c9b7d76c9238343f66c8483412bd4d9bb23349d0975f0a7d4275f2ee7a7e5de?inline=true)
**Note**:

1. Manual Sync only workings if the Sync Price toggle must be ON.

2. This can also be done in bulk following [Bulk Refresh and Sync](https://help.pricelabs.co/portal/en/kb/articles/how-often-are-my-rates-sycned-to-my-pms-and-how-does-sync-now-work#Bulk_Refresh_and_Sync).

![Notes](https://static.zohocdn.com/zoho-desk-editor/static/images/file.png/)**Note:** Both the default overnight sync and the Specify Your Own Sync Time option run **once every 24 hours;** only the timing changes, not the frequency. A gap of up to 23 hours between syncs on your dashboard is completely normal, as your listing waits for its next scheduled daily queue. If you need rates pushed multiple times per day, you'll need to subscribe to the paid Additional Sync or Real-Time Sync add-ons.
## Additional Sync Options
PriceLabs offers additional options to **schedule syncs at specific times**. You can find these under **Account > [Settings](https://pricelabs.co/account_settings)**:
### Timed Sync (Scheduling When Listings Get Price Updates)

1. **Specify Your Own Sync Time**

  1. This allows you to specify what time you want your daily sync to happen.

2. **Additional Sync**

  1. This allows you to schedule additional automatic daily sync

  2. Additional cost: $1/listing/month

For more details, refer to: [**Scheduling When Your Listing Syncs (Timed Sync)
**](https://help.pricelabs.co/portal/en/kb/articles/timed-sync)

### Real-Time Sync (For Hotels)

1. Real-Time Sync is a paid add-on feature that allows PriceLabs to sync whenever booking webhooks are received. 

2. This enables up to 24 automatic syncs per day for supported PMS connections.

3. Additional cost: USD 2 per unit/month
For more details, refer to: [**Real-Time Sync**](https://help.pricelabs.co/portal/en/kb/articles/real-time-sync#Before_You_Start)
## Sync Options Comparison

| Sync Option | How It Works | Frequency | Best For | Cost |
|---|---|---|---|---|
| Automatic Sync | PriceLabs automatically pushes rates once per day overnight. | 1 sync/day (between 23:00/00:00 and 12:00/13:00 GMT, depending on daylight savings time) | Most users who only need daily updates. | Included |
| Manual Sync | Trigger a sync on demand by clicking Sync Now from the listing calendar (or via Bulk Refresh & Sync). | Whenever you manually initiate it. | Immediate updates after changing settings or adding a new listing. | Included |
| Timed Sync (Additional Sync) | Schedule when your listing syncs and optionally add extra daily syncs. | Custom daily sync time plus additional scheduled syncs. | Users who need updates at specific times during the day. | $1/listing/month for Additional Sync |
| Real-Time Sync | Automatically syncs whenever booking webhooks are received from supported PMS connections. | Up to 24 syncs/day. | Hotels and high-volume operators who need near real-time pricing updates. | $2/unit/month |

## **Sync Now Reliability:**

- Sync Now works **99.97%** of the time.

- If there are temporary connectivity issues with your PMS, multiple attempts may be required, causing slight delays.

- Refresh your page after clicking **Sync Now** to check the **Last Synced** time on the dashboard or below the Sync Now button on the calendar view.
![image](https://help.pricelabs.co/galleryDocuments/edbsn379d2e3e4d418e0d5a9a05ab0072e36959e9809868b04533c85538d07052b90f7b850214336dad6d8601e5400a2ba0f9?inline=true)

## Bulk Refresh and Sync

If you manage many listings, syncing each one individually can be time-consuming. Instead, use:

1. **Account-Level Sync** – Sync all listings in your PMS account at once.

2. **Group-Level Sync** – Sync only a specific group of listings.

### **How to Use Account/Group-Level Sync**

1. Navigate to **Dynamic Pricing** > **[Customizations](https://pricelabs.co/customization)**.

2. Click the **three dots** on the right-most side.

3. Click **Refresh Listings in Account (or Group)** and **"Sync Now"** to sync all listings in the selected group/account.

**Account Level
![image](https://help.pricelabs.co/galleryDocuments/edbsn8e35968f9537d7d05c3bc251614aed155bb30bb2f5cc35853d6279dd58c9ff5266118e2f9f4976dfd2deaa224292ff13?inline=true)****
****Group Level
****![image](https://help.pricelabs.co/galleryDocuments/edbsn1a8af5a1ff5646420dab3f96449794e37fe669be66f20b97cf357f1d2462093416c81ca16d663a17038bdacdef0c0026?inline=true)
**

##

## Video:

&amp;amp;amp;amp;amp;lt;br&amp;amp;amp;amp;amp;gt;
