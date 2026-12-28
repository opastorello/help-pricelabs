---
title: "How to Integrate PriceLabs with Rentlio"
permalink: "rentilo"
article_id: "388498000006733107"
source: "https://help.pricelabs.co/portal/en/kb/articles/rentilo"
category: "dynamic-pricing/integration/n-s"
updated: "2025-12-19"
created: "2019-09-05"
tags: "pms integration, rentilo"
---

# How to Integrate PriceLabs with Rentlio

PriceLabs can send **daily rates** and **minimum stay requirements** to Rentlio for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Rentlio Account

1. Log in to your Rentlio account.

2. Click on your profile then select **DEVELOPERS**

3. Click **GENERATE KEY** and copy your **Rentlio API Key**

![image](https://help.pricelabs.co/galleryDocuments/edbsne1ddbd32950619f810687131154a023f124cec0b7b256edf6929b691ca4249b751e74b17e8fef06d9af2fe1051462f17?inline=true)

## Step 2: Connecting Rentlio to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Rentlio**" from the dropdown.

4. Enter your **Rentlio API Key** then click **Connect
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn350e8d3b8376de08c58c3033f57c59802eb8cbf8864d5fc819628dfe3cf2d7c546e4bf7a8f3fbe8012576fcaae5520a4?inline=true)

5. Once connected, your Rentlio listings will appear in your PriceLabs dashboard.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Rentlio account to verify updates

## Rate Plan Offset Adjustments
The PriceLabs calendar will reflect the **Standard Per Day Rate** by default.  If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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

### Per Occupancy Rate Plans

If your **Rentlio** unit types have **'Per Occupancy' rate plans**, they will be imported with the **'Update Type' set to None**, as shown in the screenshot above.

You can update the **Update Type** to:

- **'Price'** – for price updates only

- **'Price and Restrictions'** – for both price and restrictions updates

If you want to sync **'Per Occupancy' rate plans** in Rentlio, you can also set up **Extra Person Fees** in **PriceLabs**. These fees will be added on top of the daily rates and applied to **Per Pax rate plans** in Rentlio.

![Notes](https://static.zohocdn.com/zoho-desk-editor/static/images/file.png/)Note: **Extra Person Fees** do not apply to 'Per Day' rate plans.

## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Rentlio integration should run smoothly!
