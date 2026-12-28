---
title: "How to Integrate PriceLabs with Apaleo"
permalink: "how-to-integrate-pricelabs-with-apaleo-26-11-2024-14-12-2026"
article_id: "388498000627347230"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-apaleo-26-11-2024-14-12-2026"
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-15"
created: "2026-12-15"
---

# How to Integrate PriceLabs with Apaleo

PriceLabs can send **daily rates, minimum stay requirements, **and **check-in/check-out restrictions** to Apaleo for up to 730 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

1. Before proceeding with the integration, keep the following in mind:

  1. Only "**Overnight**" rates and **base rate plans** can be updated by PriceLabs.

  2. Only "**Bedroom**" type units can be synced with Apaleo.

2. Pricing Window:

  1. For existing users, you are currently setting prices for up to 365 days. If you wish to increase it to 730 

    1. Re-import your listings in PriceLabs following **Step 2. Connecting Apaleo to PriceLabs **below.
    2. Reach out to [support@pricelabs.co](mailto:support@pricelabs.co) to request pricing window extension.

  2. New listings will be given 540 days pricing window.

    1. Reach out to [support@pricelabs.co](mailto:support@pricelabs.co) if you wish to request pricing window extension.

## Step 1: Prepare Your Apaleo Account

1. Log into your Apaleo account.
2. Set up a **Base Rate Plan for each listing **you wish to import to PriceLabs**.** Only base rate plans can be imported from Apaleo. Derived rate plans cannot be imported or updated due to Apaleo's limitations. If you don’t have a base rate plan, follow these steps:

  1. On the left side panel, navigate to "**Properties**" and access your listing

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d97a99a21bd12172612e43452db6b7960bb6e963bac131c52022d29d3598c0f7b?inline=true)

  2. Click on the "**Rates**" dropdown and choose "**Rate plans**"

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d6789cdaec1243263b64d2cccca4ac7629e6e1ed57efb8f92c0d7b28b441ea2aa?inline=true)

  3. Click on "**New rate plan**" and set up your rate plan

![image](https://help.pricelabs.co/galleryDocuments/edbsndba4d6e4c0da07cb42b24eabfad38b975483c75e712e49f6ca3ee8de4fed491bb49411f53e6a3fc6c315a612bd6889bd?inline=true)

  4. Assign the right **Unit Group**: Ensure the correct unit group is assigned to the rate plan, and set the time slice to "**Overnight**." We do not support "Day Use."

![image](https://help.pricelabs.co/galleryDocuments/edbsn52975eea8e851d56520c40bb5c4fec03719e3ea4c65e072f1aeb3eee3193cbf2aa258b06cc68cb576cc35fbdd3863c6d?inline=true)

  5. Add **Booking Periods**: Ensure booking periods are set for your rate plan. You can define a longer rate period in Apaleo, but PriceLabs can only update rates for up to **1 year from the current date**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn9214563c1f0b78388d7bf191483aeea7461008dd7ccc7a88f256d440937908de675de7116b071eb4d94ba0534159a1c6?inline=true)

  6. Set the Pricing rule to "**Manually managed rates**"

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d713514a2a332460d969abfffb4f08c12a4e84b390acaee8be753152cc1096f1f?inline=true)

3. Add a **Base Price**:

  1. Go to **Prices** > Select Overnight > click on the 3 dots > Prices.

![image](https://help.pricelabs.co/galleryDocuments/edbsn52975eea8e851d56520c40bb5c4fec03cb7e77910bf971424d83836f9e5fc713cc341860c75c3d90e78e9cdb34fdcd8d?inline=true)

  2. Enter the **Start and End Date**, select **Set Single Price** from the dropdown,

![image](https://help.pricelabs.co/galleryDocuments/edbsnaf283e0824d00d573b1aa4a86cf8a2dcaab4f3ff0c0c2e2df61c0bfde82379bfe62c96171909ee66e651b4a24c6c88eb?inline=true)

  3. Set the base price of your choice under "**Single occupancy price**", then click Apply.

## Step 2. Connecting Apaleo to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Apaleo** from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d3ea0d44497ea015a844a0e9569061c1a81f59f2b3868be69b9f4a3515db23970?inline=true)

4. Click "**Connect with Apaleo**" and you will be redirected to Apaleo's website to authorize PriceLabs to pull your properties.
5. Once connected, your Apaleo listings will appear in your PriceLabs dashboard.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Apaleo account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements** will appear under **Rates **→ **Rate plans **→ **Prices** as shown below.

![image](https://help.pricelabs.co/galleryDocuments/edbsn89f89270f55c7b28bfe5643e251a4195f0e2abd86f56b6ab737cf9ae8434b1a8a7b07420091866a387d5bb0549f45cd4?inline=true)

## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in Apaleo for a given property. A **default rate plan** is required for your Apaleo property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen

![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage** to the rate plans. There are 3 options under **'Update Type'**:
  - **Price and Restrictions**: Updates both the price and restrictions for the rate plan.
  - **Price**: Updates only the daily price.
  - **None**: Skips the rate plan entirely.

![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.
![Info](https://static.zohocdn.com/zoho-desk-editor/static/images/info.png/)While Apaleo integration does not support Length of Stay (LOS) adjustments via PriceLabs, similar effects can be achieved by using the Rate Plan Offset Adjustment described above.
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Apaleo integration should run smoothly!
