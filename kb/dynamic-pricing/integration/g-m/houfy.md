---
title: "How to Integrate PriceLabs with Houfy"
permalink: "houfy"
article_id: "388498000035782351"
source: "https://help.pricelabs.co/portal/en/kb/articles/houfy"
category: "dynamic-pricing/integration/g-m"
updated: "2026-12-16"
created: "2021-05-20"
tags: "houffy, houfy"
---

# How to Integrate PriceLabs with Houfy

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/check-out restrictions** to Houfy for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. Existing **last-minute, weekly, and monthly discounts** in **Houfy** will still apply after connecting to **PriceLabs**. However, all **seasonal and calendar rates** will be overwritten with each PriceLabs update.

## Step 1: Prepare Your Houfy Account

1. Log in to your Houfy account.

2. Ensure your **Houfy listings** are **fully set up**, including the** initial nightly rates**, before importing.

  1. Listings that are **missing an overview** or **unverified** will not be imported.
![image](https://help.pricelabs.co/galleryDocuments/edbsna37d12eb9eb99af0eba2c52a568e4bcb6f3d05cd0a87fdcedbcd0017ad638d107c9d244c1f63f039d580a1a206872c6c?inline=true)

3. Navigate to **Settings**. Locate **API Access Token**, click "**Show**", then **copy your API Key**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=o6k5e65d51577497d49b8a5007739243d3648)

## Step 2: Connecting Houfy to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**Airbnb/Houfy/Vrbo**" and choose **Houfy **from the dropdown.

4. Enter your **Houfy API Access Token** on the **Access Token field** then click **Connect**
![image](https://help.pricelabs.co/galleryDocuments/edbsn173b132fb215c728b27a9be337244f4ebc7733161af77a9b9d4ffcdd974a0746f4227b74024c28a872fc4f7b5ee249eb?inline=true)

5. Once connected, your Houfy listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Houfy account to verify updates:
  1. Your PriceLabs **rates **and **minimum stay requirements** will appear on the **individual listing ****calendar**** in Houfy** as shown below:

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=o6k5ea6fb0f63aa184cdf839d63230a8ef6c6)

## Additional Setup Options/Features Supported

### Syncing PriceLabs with other channels e.g. Airbnb and Vrbo
If you're connecting Houfy and other channels, like Vrbo and Airbnb to PriceLabs, calendars won't sync between them. To block booked dates across platforms, set up an **iCal connection** between Vrbo and Airbnb. Check our **[blog for a step-by-step guide](https://hello.pricelabs.co/syncing-your-airbnb-and-vrbo-calendars-using-ical/)**.
### Mapping Listings
To **avoid double billing**, map your listings across channels by following **[our mapping guide](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings#How_to_Map_Listings)**. If you're using PriceLabs' **estimated base price**, set a base price for the **parent listing**, as ***estimated prices don’t transfer*** to child listings.
### Pricing Offset

Once mapped, use the **pricing offset** to adjust for commission differences. Set your **pricing offset customization** and **check-in/out restrictions** for **Houfy at the account level** from the **Customizations Page** to apply the settings to all listings at once.

# Next Steps

### ✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Houfy integration should run smoothly!
