---
title: "How to Integrate PriceLabs with Stayntouch"
permalink: "how-to-integrate-pricelabs-with-stayntouch"
article_id: "388498000329330441"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-stayntouch"
category: "dynamic-pricing/integration/n-s"
updated: "2026-05-11"
created: "2025-05-13"
tags: "pms integration, stay n touch, stayntouch, stayn touch, stay ntouch, integrations, stay touch"
---

# How to Integrate PriceLabs with Stayntouch

PriceLabs can send **dynamic rates and extra guest fees** to **Stayntouch** listings for up to **365 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Before You Start**

- You must reach out to Stayntouch at [integrations@stayntouch.com](mailto:integrations@stayntouch.com) and request them to enable your property for PriceLabs.

- Once Stayntouch team has enabled your property for PriceLabs, they will send you the following credentials in a separate email:

  - Client ID

  - Client Secret

  - Auth URL

  - Connect URL

- After you have received the above credentials from Stayntouch and once initial rates and availability is defined for all your room types in Stayntouch, now you are ready to connect your property with PriceLabs.

## **Step 1: ****Connect Stayntouch to PriceLabs**

1. Log in to **PriceLabs**.

2. Click **"Add your listings"** on the dashboard.

3. Select **Stayntouch** from the drop-down menu.

4. Enter the following credentials and click **Connect**. Kindly note that the Auth URL and Connect URL should have only the base URL. For example, [https://xxx.stayntouch.com/](https://xxx.stayntouch.com/) and [https://xxx.stayntouch.com/](https://xxx.stayntouch.com/)

> ![image](https://help.pricelabs.co/galleryDocuments/edbsn1e280e518d46063a5850b4887b47b0db96b822dbc78eb7361d37cc5348d376ee370b6e4053314fb18e166fa7388d6e5e?inline=true)
Your listings should now be added to your Pricing Dashboard.
## **Step 2: Set Bedroom Count in PriceLabs**

Since Stayntouch does **not** send bedroom counts to PriceLabs, you must set it manually:

1. Go to **Dynamic Pricing > Manage Listings**.

2. Click the **pencil icon** under the **BR Count** column.

3. Select the correct **number of bedrooms** and click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn48c005645a7adc9828cfd9c4cbffca0c0c172a87b7016e81cfb6f25713b95df31856886bc256f8ce4cd5c03c5fe1832a?inline=true)

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Stayntouch account to verify updates

## **Additional Options
**

#### **Updating Prices for Different Occupancies**

In order to have the prices application for all occupancies for your Stayntouch listings, you are required to set up extra person fees. You can do so by setting extra person fees like below. To learn more about extra person fees, click [**Extra Person Fee**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee).

![image](https://help.pricelabs.co/galleryDocuments/edbsndc821c82b8113145f6a6c300f35a7d6016bd2b1cfc55c87d2f3e49089b98c379bba72ae35386fb1ece16ad9a984be1aa?inline=true)

## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in Stayntouch for a given property. A default rate plan is required for your Stayntouch property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
### Changing and Reviewing the Default Rate Plan

1. Access your listing's Pricing Calendar

2. On the right-side panel, locate "Rate Plan Customization" and click the "eye" icon to access the customization screen

![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a fixed amount or percentage to the rate plans. There are 3 options under 'Update Type':
  - Price and Restrictions: Updates both the price and restrictions for the rate plan.
  - Price: Updates only the daily price.
  - None: Skips the rate plan entirely.

![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "Save Rate Plans" to save and apply your changes.

![Alert](https://static.zohocdn.com/zoho-desk-editor/static/images/exclamation.png/)Kindly note that due to Stayntouch API limitations, the price updates for your room types might take several minutes based on the number of active rate plans which are enabled to receive updates from PriceLabs. 
#### Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Stayntouch  integration should run smoothly!
