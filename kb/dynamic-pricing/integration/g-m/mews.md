---
title: "How to Integrate PriceLabs with Mews"
permalink: "mews"
article_id: "388498000007088811"
source: "https://help.pricelabs.co/portal/en/kb/articles/mews"
category: "dynamic-pricing/integration/g-m"
updated: "2025-12-15"
created: "2020-02-19"
---

# How to Integrate PriceLabs with Mews

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/****check-out restrictions** to Mews for both single and multi-unit listings for up to **365 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Mews Account

1. Log in to your Mews account.

2. Navigate to **Marketplace **→ **Revenue management**

3. Locate **PriceLabs **and click on **See more**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=jjd2u50a0a52265924b17996a61f96e889506)

4. Click on the key icon and copy your Mews Access Token
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=jxx9te23c1102eeba45e2abf53afb9855b909)

## Step 2: Connecting Mews to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Mews**" from the dropdown.

4. Enter your** Mews Access Token** and click **Connect
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn970e22768a3981a74c65a0f7c407b9219224c11c86d51680985bffa2fc04a8b0d478ea11dab9ea08de2bdc99eac97d40?inline=true)

5. Once connected, your Mews listings will appear in your PriceLabs dashboard

## Step 3. Set Your Bedroom Count

Mew API does not send the bedroom count during import. To set the bedroom count of your listing, follow the steps below:

1. Navigate to **Dynamic Pricing > **[**Manage Listings**](https://pricelabs.co/mappings)

2. Look for your listing with the unavailable bedroom count and click the pencil (![image](https://help.pricelabs.co/galleryDocuments/edbsn5edaba8b959b898d33794e464ae1fb81535f4ded6968e765dd5a6e24a0b9417d4c34204ef192fd9a4a59b2e6770be901?inline=true)) icon under the **BR Count** column

3. Select the correct number of bedrooms, then click the check (![image](https://help.pricelabs.co/galleryDocuments/edbsnfce4096d4eb01f09ba9bc56de72834c62e97ef49262c263233c38334c6f290b58d05e28d084f98884d6dbee77faf7d66?inline=true)) button
![image](https://help.pricelabs.co/galleryDocuments/edbsne56e7557a0aeece51d672c77609c583d054ea58aa8921e43126a4cc68dbd543057f9086c69c92fed799bbb4cb71daa38?inline=true)

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push up+dates immediately.
4. Check your Mews account to verify updates

  1. Your **PriceLabs rates** will always appear under your **Pricing table**. To view them, go to **Reservations → Rates Management → Rates**, click on a rate plan, and select **Pricing**.

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=9a08t8f6798dd3a9445ae9c6c32dd7c1e05aa)

  2. Your **PriceLabs minimum stay requirements** will appear under **Accommodation → Restrictions**.

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=9a08t1f22839f7fdc4146a2e823fccbdd8a6a)

## Rate Plan Offset Adjustments
PriceLabs can update base rates plans in Mews but not derived rates for a given property. A **default rate plan** is required for your Mews property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. 
To set a default rate plan, use one of the following methods:
1. **Set a rate plan as Best Available Rate (BAR)** – If you designate a rate plan as **BAR**, it will be considered the default.
2. **Include "standard" in the rate plan name** – Any rate plan with "**standard**" in its name will be treated as the default.

Make sure to use one of these two methods to define a default rate plan. If no **default rate plan** is set, **PriceLabs** will automatically select the **first available rate plan** as the default. If you'd like to view prices for any other rate plan, simply change the default rate plan.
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
✅ With these steps, your PriceLabs-Mews integration should run smoothly!
