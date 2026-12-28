---
title: "How to Integrate PriceLabs with Avirato"
permalink: "how-to-integrate-pricelabs-with-avirato"
article_id: "388498000294908106"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-avirato"
category: "dynamic-pricing/integration/a-f"
updated: "2025-08-02"
created: "2025-02-04"
tags: "pms integration, avirato"
---

# How to Integrate PriceLabs with Avirato

PriceLabs can send **daily rates** to Avirato for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Before You Start
**
Before proceeding with the integration, ensure that:

1. You have an API user created in Avirato PMS.

2. You will need the API user's email ID and password of the API user to connect Avirato with PriceLabs.

## **Step 1: Preparing your ****Avirato account**

1. Log in to your Avirato account.
2. Click on **Usuarios Y Seguridad** to access the API user settings.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9d486d1fb898a70dead714ebae7cf59da4b30b4c84190a9bda09713827a12f890b936fd2ca4ea2642c5ea0ad7a4c76d7?inline=true)
3. Click on the **Usuarios** dropdown to see existing API users.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1c77678d4fccb050db60f0f3b78987d73989b3610488904b437d6609bd98596a7611c3c12093cd553fc4e51fbe08abc0?inline=true)

4. You can use one of the existing API users or create a new one for PriceLabs connection. If you wish to create a new API user for PriceLabs. Click on the **first option in the Usuarios dropdown**.

5. Enter the following details:

  1. Nombre (Name)

  2. Email (valid email address)

  3. Ensure Usuario API is toggled ON.

  4. Click Guardar (Save).
![image](https://help.pricelabs.co/galleryDocuments/edbsn0737efc3f55e7c60551cd74d615cca8014b98548260eb06c550309692431c4fae41a5abbc346088ebd8a1450a0a8cb6f?inline=true)

6.  Avirato will send an email to the provided address with a password setup link.

7. Set a password and note it down for future reference.

## Step 2: Connecting Avirato to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Avirato **from the dropdown.

4. Enter your **Avirato Username** and **Password, **and select your property's **currency**, then click **Connect**.

  1. Avirato does not provide currency information, so select the correct currency during import. To change the currency later, re-import your listings.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc7c3b1e067062c6f7ab799530beca963be46aca6953d8f6e62b24066f608629f63fb282e8ed0df1a192f90b1a6f69f2a?inline=true)

5. Once connected, your Avirato listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Avirato account to verify updates

## Rate Plan Offset Adjustments
PriceLabs can update all the master rate plans in Avirato for a given property. A **default rate plan** is required for your BBPlanner property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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
✅ With these steps, your PriceLabs-Avirato integration should run smoothly!
