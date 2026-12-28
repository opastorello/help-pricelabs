---
title: "How to Integrate PriceLabs with Zeevou"
permalink: "zeevou"
article_id: "388498000006733141"
source: "https://help.pricelabs.co/portal/en/kb/articles/zeevou"
category: "dynamic-pricing/integration/t-z"
updated: "2026-05-05"
created: "2019-09-26"
tags: "pms integration, rate plans"
---

# How to Integrate PriceLabs with Zeevou

PriceLabs can send **daily rates**, **minimum stay, check in/out restrictions and Extra Person fees **to Zeevou for up to **720 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. PriceLabs supports both single and multi-unit listings in Zeevou.

2. Listings under 1 Zeevou account cannot be split into multiple PriceLabs accounts.

## Step 1: Prepare Your Zeevou Account

1. Log in to your Zeevou account.

2. Set up your listing location
  1. Navigate to Listings, and open your listing

  2. Enter your location details in their respective fields then click Save

## Step 2: Connecting Zeevou to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Zeevou **from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsnb23f358539bfe3815be1c1a7890d10e2a1aaf0a2a82110eb30b31f7d96dd22514ec5e29f81f4d71f719ea26b6fd5efd5?inline=true)

4. Click "**Connect with Zeevou**" and you will be redirected to Zeevou's website to authorize PriceLabs to pull your properties. Click "**Grant**" to confirm.

![image](https://help.pricelabs.co/galleryDocuments/edbsn3f75593c5017b19731e94def700d463702f67bcd28ba2f8305132c4b0dc84c6bd0c86db6fa90eb6576ac4d34d357828f?inline=true)

5. Once connected, your Zeevou listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Zeevou account to verify updates:
  1. Your PriceLabs **rates, ****minimum stay and check in/out restrictions **will appear on the **[Zeevou Rates and Availability Calendar](https://support.zeevou.com/using-zeevou/rates-availability-calendar/)** as shown below in the screenshots. 

![image](https://help.pricelabs.co/galleryDocuments/edbsn78d7c96f16099c0bff7c451486ca63729e3ececf3ced4f19b9871cf0ee208bbbcc925f1f0abdee852d028551d1e4366c?inline=true)
  2. The Extra Person Trigger (after how many persons the Extra Person Fee would be applicable) is setup in PriceLabs and reflected in the Zeevou UI as shown below. ![image](https://help.pricelabs.co/galleryDocuments/edbsne42750d793910dd5a2449df0dae88a41aa1c0b6d76dfa113a2d388f369d7b77a9b363655242d04e6b3d18beeaffca240?inline=true)
  3. The Extra Person Fee for the respective property will be reflected on the **[Zeevou Rates and Availability Calendar](https://support.zeevou.com/using-zeevou/rates-availability-calendar/) **and will be applicable in the bookings.

## Rate Plan Offset Adjustments
PriceLabs can update all base rate plans in Zeevou for a given property, including the four rate types it supports: **Non-Refundable, Early Bird, Flexible, and Monthly**. A **default rate plan** is required for your Zeevou property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Zeevou integration should run smoothly!
