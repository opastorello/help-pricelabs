---
title: "How to Integrate PriceLabs with Airbnb"
permalink: "how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration"
article_id: "388498000176000620"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration"
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-15"
created: "2023-12-14"
tags: "reconnect airbnb, reconnect, airbnb import, airbnb"
---

# How to Integrate PriceLabs with Airbnb

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/out restrictions** to Airbnb for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Disconnect PMS/Channel Manager:** If you’ve used a Property Management System (PMS) or Channel Manager before, make sure it's no longer connected to your Airbnb account. Here's [How to check if a PMS is connected to your Airbnb Account?](https://help.pricelabs.co/portal/en/kb/articles/how-to-check-if-a-pms-is-connected-to-your-airbnb-account)
2. **Integrate with PMS, Not Airbnb:** If you're still using a PMS or Channel Manager, integrate PriceLabs with your PMS, not directly with Airbnb. Data will flow from PriceLabs → PMS → Airbnb/VRBO/other channels.

3. **Ensure Listings are Active:** The listings you want to connect must be live and bookable on Airbnb. Listings that are snoozed, have no availability, or are newly created cannot be imported into PriceLabs.

4. **Co-Host Permissions:** If you’re a co-host, make sure your permissions are set to Full Access.

5. **Pri****cing Tips in Airbnb**: Syncs from PriceLabs overwrite any prices set using Airbnb’s Pricing Tips. It is best to avoid relying on Pricing Tips for listings that are actively synced with PriceLabs.

## Step 1: Prepare Your Airbnb Account

1. Log in to your Airbnb account.
  1. If connecting multiple Airbnb accounts, sign out of the first account and log in to the second before proceeding.

2. If **Smart Pricing** is enabled on Airbnb, **turn it off**. It could conflict with the prices set by PriceLabs, causing discrepancies in your pricing.
3. If you have an existing ruleset on Airbnb and a check-in/out restriction in PriceLabs, the sync may fail. To prevent this, either delete your rulesets on Airbnb or avoid setting check-in/out restrictions in PriceLabs.

## Step 2: Connecting Airbnb to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Re-Import Listings**" (if you already have listings).
3. Select "**Airbnb/Houfy/Vrbo**" and choose **Airbnb** from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsna7a846bd7c0417c502c431a35b299200e8da81bad8ec779f970e250aa900a007ee229bb6c2db9d322ea25b619c5d8e6c?inline=true)

4. Click "**Connect with Airbnb**" and you will be redirected to Airbnb's website to authorize PriceLabs to pull your properties. Click "**Allow**" to confirm.

![image](https://help.pricelabs.co/galleryDocuments/edbsnfb3b8299a9426647fd27ec7fe39c33b5ad4a724e0ae4c588ecca01fb079ece51ee606e8048bf7172010cc2816623a07d?inline=true)

5. Once connected, your Airbnb listings will appear in your PriceLabs dashboard

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Airbnb account to verify updates:
  1. Your PriceLabs **rates **will appear on the **Airbnb calendar** as shown below:

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d0db4ab5e744617a130b4b93ba419b1659927cd2ce3b9c5c7742557fcaf4313f6?inline=true)

  2. Your **minimum stay & check-in/out rules** will appear under **Settings → Availability → Custom Trip Lengths** as shown below:

![image](https://help.pricelabs.co/galleryDocuments/edbsnc9d52e73056b4169d7968532a1062eb14d5fc2beb9ff220e0d7c7ac7d26501e08a0146a9229e5fe2e625ee0e415c23c4?inline=true)

## Additional Setup Options/Features Supported

### Syncing PriceLabs with other channels e.g. Houfy and Vrbo
If you're connecting Airbnb and other channels like Vrbo and Houfy to PriceLabs, calendars won't sync between them. To block booked dates across platforms, set up an **iCal connection** between Vrbo and Airbnb. Check our **[blog for a step-by-step guide](https://hello.pricelabs.co/syncing-your-airbnb-and-vrbo-calendars-using-ical/)**.
### Mapping Listings
To **avoid double billing**, map your listings across channels by following **[our mapping guide](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings#How_to_Map_Listings)**. If you're using PriceLabs' **estimated base price**, set a base price for the **parent listing**, as ***estimated prices don’t transfer*** to child listings.
### Pricing Offset

Once mapped, use the **pricing offset** to adjust for commission differences. Set your **pricing offset customization** and **check-in/out restrictions** for **Airbnb at the account level** from the **Customizations Page** to apply the settings to all listings at once.

## Migrating from IGMS/Beds24 Bridge to Direct Airbnb Connection 

If you've previously imported your Airbnb listing through the IGMS/Beds24 bridge, we recommend migrating to our direct Airbnb connection. Here's how to do it:
1. Import your Airbnb listing(s) to PriceLabs directly by following the **steps above**.
2. Copy all of your customizations from the old Airbnb-IGMS/Beds24 listings to the corresponding new Airbnb listing by **mapping the old and new listings**:
  1. From the [**Pricing Dashboard** page](https://pricelabs.co/pricing), click the map listings ![image](https://help.pricelabs.co/galleryDocuments/edbsn34e2f6ee7626ac21e137b217e840ec1334b7f129f7b88a7f5c8182674921a7145536e0c40f2b83d9ce72ddc7a4b97a28?inline=true) button 
  2. Select the **Parent Listing **(old Airbnb-IGMS/Beds24 listings) from the dropdown

  3. Select your **Child Listings **(newly imported Airbnb listings) from the dropdown

  4. Click "**Map Listings**"

3. Turn ON the **Sync Prices** switch for the new Airbnb listings. Then, click **Sync Now.**
4. Review your Airbnb calendar and confirm that prices are updated correctly.

5. Turn OFF the **Sync Prices** switch for the old Airbnb-IGMS/Beds24 listings.
6. Hide or delete your old Airbnb-IGMS/Beds24 listings. 

  1. Click **Dynamic Pricing** from the top banner and go to **Manage Listings**.
  2. Go to the **Mapped Listings** tab.
  3. Click the **Trash Bin** to delete or the **Eye** to hide the old listings.

## Troubleshooting Common Issues
For common issues and their troubleshooting steps, please refer to this guide: **[PriceLabs - Airbnb integration, common questions, and errors
](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-airbnb-integration)**
## **Next Steps**
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Airbnb integration should run smoothly!**
**
