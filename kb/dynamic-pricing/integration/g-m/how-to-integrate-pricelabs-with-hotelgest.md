---
title: "How to Integrate PriceLabs with Hotelgest"
permalink: "how-to-integrate-pricelabs-with-hotelgest"
article_id: "388498000273587154"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelgest"
category: "dynamic-pricing/integration/g-m"
updated: "2026-09-30"
created: "2024-11-22"
tags: "hotel gest, hotelgest"
---

# How to Integrate PriceLabs with Hotelgest

PriceLabs can send **daily rates and ****minimum stay requirements** to Hotelgest for up to 365 days in advance.
## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Each Room type** will be **imported as a listing** in PriceLabs, with the **room count** representing the **number of units** attached to the Room type.

2. **Minimum stay requirements**: Hotelgest supports **only **[Minimum Stay Through](https://help.pricelabs.co/portal/en/kb/articles/minimum-stay-on-arrival-vs-minimum-stay-through#What_is_Minimum_Stay_Through_MinStay_Through) (explained below).**
**
  1. ****For Example: **A guest wants to book **Friday to Sunday**:
![image](https://help.pricelabs.co/galleryDocuments/edbsn0fed3ad8af6b79617d2468f274c3bb0e5217ecf5761d5b90ff85a5efe586badfb9e94f0d250d23712995454f93c03ab3?inline=true) **

  1. ✅ 1 night starting Friday (meets Friday’s 1-night requirement)
  2. ✅ 3 nights starting Friday (meets Saturday’s 3-night requirement)
  3. ❌ 2 nights starting Friday (does not meet Saturday’s 3-night requirement)

## Step 1: Prepare Your Hotelgest Account

1. Log in to your Hotelgest account

2. Navigate to **Settings** and copy your **Account Details number**. This is your "**Pcode**"

![image](https://help.pricelabs.co/galleryDocuments/edbsnf2d3e577c73d9e4b710379757657ab55b5627dc4009ddda901558019a023571418537297a9b27a64f362ed7599d7f8a2?inline=true)
3. Navigate to **Store **and search for **PriceLabs **in the available integrations                                                                                                                                                                                                                ![image](https://help.pricelabs.co/galleryDocuments/edbsn494b5981b545b4fbc6d1d023aef7ef140023ef7173936ef0f2d163ef717e592edb1034fc6be045a3179c64e1515ac8cf?inline=true)                           ![image](https://help.pricelabs.co/galleryDocuments/edbsn8309ae432535e7147102fb8ff02db1ef510debf693d680d2a7a5a59f2c7c7f707bbfc6a0c63c29894b196ff1429ae0f0?inline=true)
4. Copy the Public Token and proceed to next steps. 

##

## ![Alert](https://static.zohocdn.com/zoho-desk-editor/static/images/exclamation.png/)Note:If you click “Regenerate” after copying the token, the previously copied token will no longer be valid. You must copy the newly generated token and repeat the import using the new token. This applies at any point in the setup process, including if you regenerate the token after the initial import.

## Step 2: Connecting Hotelgest to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Hotelgest **from the dropdown.

4. Enter your **Hotelgest Public Token **and **Pcode **on their respective fields then click **Connect
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn448cd7869b00f633633c72ba876cf7146ab7a9d28ddaa24e2eb40667a75f2721a9972e54ad4f4ca6ed09674d8c1a4ae8?inline=true)

5. Once connected, your Hotelgest listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Hotelgest account to verify updates

## Rate Plan Offset Adjustments
PriceLabs can update **non-anchored (non-linked) rate plans** in Hotelgest for all room types. A **default rate plan** is required for your Hotelgest property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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

 ✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Hotelgest integration should run smoothly!
