---
title: "How to Integrate PriceLabs with Loggia"
permalink: "how-to-integrate-pricelabs-with-loggia"
article_id: "388498000257799395"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-loggia"
category: "dynamic-pricing/integration/g-m"
updated: "2026-09-04"
created: "2024-09-25"
---

# How to Integrate PriceLabs with Loggia

PriceLabs can send **daily rates** and **minimum stay requirements** to Loggia for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

Before proceeding with the integration, keep the following in mind:

1. We import both types of properties into PriceLabs: **Villas/Apartments** and **Hotels**.

2.
**Hotels:** These are set up as multi-units, with each listing representing a bedroom type, and the number of bedrooms serving as the unit count.

## Step 1: Prepare Your Loggia Account

1. Log in to your Loggia account.

2. Set up **rates** and **availability **for at least **365 days** in Loggia for **all bedroom types** that you wish to import to PriceLabs

  1. Navigate to **Availability / Prices**

![image](https://help.pricelabs.co/galleryDocuments/edbsnbca69f0dbeec7f9417451fab86963ef57c2725f48270c77b4d8410c8b4590e447e8fb1e419937ac90b9124d8d3dd35d5?inline=true)

  2. Under the **Availability Plan** tab, click on one of the dates for the property you're importing to PriceLabs

![image](https://help.pricelabs.co/galleryDocuments/edbsn946310b9a522af1172fba46563be4208958157e921477717664f25b0e3052a7440c3762d2c949c83d7ce14312591f666?inline=true)

  3. The **Edit of availability** window will open where you can set **rates **and **availability** for the next **365 days**

![image](https://help.pricelabs.co/galleryDocuments/edbsn1452d096762e03c82fab2df27440d0d520a2cf6ccc2254b26225f77d71a60668eebdb480e60d24473276d837eb7612a2?inline=true)

  4. Click the "**Save**" button

3. Fetch your **Loggia API Key
**
  1. Navigate to **Integrations **and click on **PriceLabs**

  2. Turn **ON **the **ACTIVE** toggle

  3. Copy your **API Key**

  4. Then click **Save**

![image](https://help.pricelabs.co/galleryDocuments/edbsn694a1ae2caa3dc39e2f4d3678e51d9bdc4f760fedfff5d9243d94b6f0a31dbbd412631df4b80c8d611fc2f9c3b42c521?inline=true)

4. Fetch your **Loggia Page ID** for each page you're syncing with PriceLabs

  1. Hover your mouse over your page name to show your **Page ID**

![image](https://help.pricelabs.co/galleryDocuments/edbsn74a03f3432861bf21e4779bb69f4ca180bb6bcb89a84adb6041782b15bb65703fba63f83f4a10a4c44a0afb1c61b4ade?inline=true)

## Step 2: Connecting Loggia to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Loggia **from the dropdown.

4. Enter your Loggia API Key and Page ID you wish to connect to PriceLabs

  1. If you're syncing multiple Page IDs, repeat these steps to add each additional Page ID

![image](https://help.pricelabs.co/galleryDocuments/edbsn08b3721c4deb40dc788c61411947efb7cbafd6014fcaab892f2d22868c4ec48b65cd9054cb3cc3ac61bd82527aa47d60?inline=true)

5. Click **Connect**

6. Once connected, your Loggia listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Loggia account to verify updates

  1. Your PriceLabs rates and minimum stay requirements will appear on **Availability / Prices** under **Availability Plan** as shown below

![image](https://help.pricelabs.co/galleryDocuments/edbsn946310b9a522af1172fba46563be4208958157e921477717664f25b0e3052a7440c3762d2c949c83d7ce14312591f666?inline=true)

## Rate Plan Offset Adjustments
PriceLabs can update **Parent Rate Plans** in Loggia for all bedroom types of a given property. A **default rate plan** is required for your Loggia property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen

![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage** to the rate plans. There are 3 options under **'Update Type'**:
  - **Price and Restrictions**: Updates both the price and restrictions for the rate plan.
  - **Price**: Updates only the daily price.
  - **None**: Skips the rate plan entirely.

![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.

## Next Steps

✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Loggia integration should run smoothly!
