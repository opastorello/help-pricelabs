---
title: "How to Integrate PriceLabs with Tokeet"
permalink: "tokeet"
article_id: "388498000006733131"
source: "https://help.pricelabs.co/portal/en/kb/articles/tokeet"
category: "dynamic-pricing/integration/t-z"
updated: "2025-08-04"
created: "2019-09-20"
tags: "pms integration, tokkeet"
---

# How to Integrate PriceLabs with Tokeet

PriceLabs can send **daily ****rates**, **minimum stay requirements**, **weekly and monthly discounts**, and **extra person fees** to Tokeet for up to **1.5 years** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Plan Requirement**: PriceLabs integration is only available for users on the Tokeet Agent Plan or higher.

2. **Calendar Limit**: Tokeet only supports a 1.5 year pricing calendar, which cannot be extended.

3. **Rate Overwrite**: Any existing rates in Tokeet will be overwritten by the rates pushed from PriceLabs.

4. **Website Compatibility**: PriceLabs rates are now supported on Tokeet Websites, so your site will reflect the updated pricing.

5. **Account Structure**: Listings under one Tokeet account cannot be split into multiple PriceLabs accounts.

6. **Weekly and Monthly Discount**: Weekly and Monthly discounts set in PriceLabs are used by Tokeet only for direct bookings on Tokeet platform. For channels like Airbnb, Booking.com, etc, the weekly and monthly discounts needs to be directly set up on the channels.

## Step 1: Connecting Sympl to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Tokeet**" from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsnf1e72a4e3cb6da80a24b3735713c6986524fdf718ece1314d9d935adbe9d924abdcf54a882077a3c8c4dac6edadbd578?inline=true)

4. Click "**Connect with Tokeet**" and you will be redirected to Tokeet's website to authorize PriceLabs to pull your properties. Log in to your Tokeet account and click "**Continue**" to confirm.

![image](https://help.pricelabs.co/galleryDocuments/edbsne087507b31e9112d1aebb7ea0e29773cfe6e85ec4f29acd8fdcff518b9ab5296181497416979c01b643e700973c2551c?inline=true)

5. Once connected, your Tokeet listings will appear in your PriceLabs dashboard

## Step 2: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

## Step 3: Reviewing and Refreshing Prices in Tokeet

1. Head to your Tokeet Account

  1. You'll see PriceLabs daily rates for the next one year and six months rates on the rates table for your listings. You will see them as rate category "default", with PriceLabs in the rate name.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1778afb39fc5323b6161bc5439bc166b2ad35f60a3c2223392a1112ebf2b1abefb8b58b131d3f0bfb5b9f128ca98456c?inline=true)
  2. If your Tokeet rental had existing rates, these will be erased and replaced with rates from PriceLabs.

2. Manually refresh your rates in Rental Overlay as mentioned in below screenshot.
![image](https://help.pricelabs.co/galleryDocuments/edbsn218246cb90b0c32ae956f6acc028038b01da23c72509ed63e406a078023c9cedc042c7065f077d78f38a998fbda0969c?inline=true)

  1. This will allow your rates to appear on your Tokeet calendar

## Auto Push Rates to API Channels

Pricelabs rates will be auto pushed for your API Channels if both requirements are met:

1. You have set rate mapping.

2. Auto sync is enabled.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb73bdc388072741e76a4655f0a219534f967c6b25d449ec2853378e1b53fe4623fcd729c732e2f4f4992aa48993c035f?inline=true)

Same thing applies to CM2 channels like [Trip.com](http://trip.com/) and Tiket.

1. For these CM2 channels rate mapping should be set and Auto sync should be ON.

2. If no rate mapping record is found for the room, it will push the Tokeet category & Channel rate plan that was selected in the last manual rate push, like for Holidu, GVR, Marriott and Rentals united.

### Exception for Expedia

Rates will not be automatically pushed to Expedia. If you have listings connected to Expedia via Tokeet, please manually push the prices.

### Does the feature turn on automatically?

No, it works only when below two conditions are met:

1. Rate mapping added for respective channel
2. Auto sync toggle enabled for respective channel

### When are the rates pushed?

PriceLabs syncs your prices with Tokeet once daily. If you have made any changes with the pricing or simply want to push updates immediately, you can click Sync Now from your PriceLabs Calendar and the rates will reflect in Tokeet in a few minutes.
![image](https://help.pricelabs.co/galleryDocuments/edbsn19a7228ed4fbcd90d5cb6f0a985a8a8b5b2ca7bf2e97e7ee46bd16f8c34994428a41b0dea40d8c6805a957abe00e1f12?inline=true)

### How do you opt out of "Auto Push Rates to API Channels" if you want?

In Rates tab, disable Auto Sync toggle if user does not want to use this feature.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1a8cc8d66cc1332b719ce209fbbb5301125193cbc5f1f942dec36da00777ffb5ba076dde6de86b12daa8556c0bc22bb3?inline=true)

## Troubleshooting Common Issues

### Refreshing PriceLabs Rates on Your Tokeet Calendar
If your PriceLabs rates aren’t appearing on the Tokeet calendar, try a manual refresh:

1. Go to the Base Rate Settings for the rental and click Save.
2. Open the Rates Table, click on one of your PriceLabs rates, and click Save again.
3. Finally, refresh your browser page to view the updated rates.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Tokeet integration should run smoothly!
