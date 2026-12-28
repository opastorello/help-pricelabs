---
title: "How to Integrate PriceLabs with Lodgix"
permalink: "lodgix"
article_id: "388498000007102022"
source: "https://help.pricelabs.co/portal/en/kb/articles/lodgix"
category: "dynamic-pricing/integration/g-m"
updated: "2025-10-19"
created: "2020-02-19"
tags: "pms integration, lodgix"
---

# How to Integrate PriceLabs with Lodgix

PriceLabs can send **daily rates** and **minimum stay requirements** to Lodgix for up to 365 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/13TuzGIbIxiLEEOvJfiISt4n6kVZCFhgCbPtDaalpr4k/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. Once your Lodgix account is connected to PriceLabs, you can no longer edit the rates in Lodgix. Hence, **sync must be turned ON immediately** after importing Lodgix listings to PriceLabs.
2. **PriceLabs **only sends **nightly rates** to Lodgix. Any existing **weekly or monthly rates** in Lodgix will **remain unchanged** for bookings made through your website or entered manually.

## Step 1: Prepare Your Lodgix Account

1. Log in to your Lodgix account.

2. Set up the **location coordinates for ****all listings **you wish to import to PriceLabs
  1. Navigate to **Properties → List All Properties → Edit Property**

![image](https://help.pricelabs.co/galleryDocuments/edbsn2d66017b11326397f5a47717088b4f42b0b2c129a8ba75bbc84c7eb53c7a0ad62c29da21462b62e84fb1756e8d3f1cce?inline=true)

  2. Go to the **Address **tab and fill in your listing address. Your **Latitude and Longitude** will be automatically set based on your address details.

![image](https://help.pricelabs.co/galleryDocuments/edbsn65cc6050abdf24b6dd04c84d6237efbb4882ad5b9bf04187a59de466e1219dade95c1b5d7152ca3522b7a04fefc6c417?inline=true)

  3. Click on **Fill Address** to save

3. Enable PriceLabs in Lodgix

  1. Navigate to **Calendar ****→**** Dynamic Pricing → PriceLabs** and turn **ON **the "**PriceLabs Enabled**" toggle

  2. Under the Enabled column, tick the boxes for all listings  you wish to import to PriceLabs

  3. Copy your API Key

![image](https://downloads.intercomcdn.com/i/o/183234909/bbf7108bc8e5b57d334b23cb/2020-02-07_16-31-01.png)

## Step 2: Connecting Lodgix to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Lodgix **from the dropdown.

4. Enter your **Lodgix API Key** in the API Key field then click **Connect**

![image](https://help.pricelabs.co/galleryDocuments/edbsn84c7cf8c60a1dab14c062f36127b836945cec5b7cfd52a8feb1d2928ae9ea3582c89a097c03d5e3bf3a3addc495fc5c4?inline=true)

5. Once connected, your Lodgix listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Lodgix account to verify updates

  1. Your PriceLabs rates and minimum stay requirements will appear under **Calendar → Visual Rates Tape** as shown below

![image](https://help.pricelabs.co/galleryDocuments/edbsna001d68081ed70e6b689e42757b609c0f330eb7d81abf94a68d4fde2ae240e853e83519a1e5ebe365fd71ca194cfd696?inline=true)

  2.

The **VRT** will become **read-only**, as data from a third party **cannot be overwritten**, and the **Save** button will be inactive. All **rates and rules interfaces** set up in **Lodgix** will remain unchanged, but this data will be ignored.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Lodgix integration should run smoothly!
