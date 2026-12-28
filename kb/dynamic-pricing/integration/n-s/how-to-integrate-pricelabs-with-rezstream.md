---
title: "How to Integrate PriceLabs with rezStream"
permalink: "how-to-integrate-pricelabs-with-rezstream"
article_id: "388498000497973753"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rezstream"
category: "dynamic-pricing/integration/n-s"
updated: "2026-03-26"
created: "2026-03-26"
tags: "pms integration, rez stream, rezstream, integrations"
---

# How to Integrate PriceLabs with rezStream

PriceLabs can send **dynamic rates, minimum stay restrictions and check-in and check-out restrictions** to **rezStream **listings for up to **730 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Step 1: Connect rezStream to PriceLabs**

1. Log in to **PriceLabs**.

2. Click **"Add your listings"** on the dashboard.

3. Select **RezStream **from the drop-down menu.

4. Click on "**Connect with Rezstream**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn69d936494964d570635f0b3af53afea31fcc2aaa7c00ca26ed239999cd811983984fd76b27fe4fa380fdb12659b5e242?inline=true)
5. You will be redirected to rezStream website, kindly proceed to login with your credentials. If you are already logged in to your rezStream account, skip to the next step.                                                                                                                            ![image](https://help.pricelabs.co/galleryDocuments/edbsndcdb04d3b22467db189f59c381b9e3974c8b1640ec2a45b47964d2ca7731ea0c23ae0691bb2c28a5c31a8491c4f46f20?inline=true)

6. Select the property that you wish to connect with PriceLabs and click on **Accept**                                                                                                                                                                            ![image](https://help.pricelabs.co/galleryDocuments/edbsn440a3a68c5f2057ca72c757e8e89836f21268856fdcb8bbd9dbfa1041c84ecb62d2b86c9dd5577cde4a81499a0432ff6?inline=true)
7. You will then be redirected to your PriceLabs account. Your listings should now be added to your Pricing Dashboard. Kindly note that each unit type of the selected property in rezStream will be imported as a listing in PriceLabs.

## **Step 2: Set Bedroom Count in PriceLabs**

Since rezStream does **not** send bedroom counts to PriceLabs, you must set it manually:

1. Go to **Dynamic Pricing > Manage Listings**.

2. Click the **pencil icon** under the **BR Count** column.

3. Select the correct **number of bedrooms** and click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn48c005645a7adc9828cfd9c4cbffca0c0c172a87b7016e81cfb6f25713b95df31856886bc256f8ce4cd5c03c5fe1832a?inline=true)

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your rezStream account to verify updates

## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in rezStream for a given property. A default rate plan is required for your rezStream property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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

![Alert](https://static.zohocdn.com/zoho-desk-editor/static/images/exclamation.png/)Kindly note that the price updates for your room types might take a few minutes based on the number of active rate plans which are enabled to receive updates from PriceLabs. 
## Special Scenarios:

### ⚠️ Unit Type Mapping Across Multiple Properties

In certain cases, a **unit type may include units that belong to different properties**. Since PriceLabs expects each unit type to map cleanly to a single property, this can create inconsistencies during import. 

#### What happens in such cases?

-
If a unit type contains one or more units from a different property, **the unit type will not be imported and is considered as a split set up.**
-
You will see an error message (refer to the screenshot below), and the import will be blocked for that unit type.                                                                                                                                                     ![image](https://help.pricelabs.co/galleryDocuments/edbsnc228a52ae5fa9f858f7dd6ecce8e2a2661b034abe74260dbe0453432f9a066ebbf13f43d8676bb63ea8afd1718c6af8e?inline=true)

👉 In this scenario, please **reach out to our support team**. We can review your account and add a backend exception to allow this split set up.

Once the exception is applied, you will be able to successfully import the affected unit type.

### Special Handling: Majority-Based Mapping
In some cases, we apply a majority rule to determine the property mapping:
-
If most units within a unit type belong to a single property, we will assign **all units in that unit type to that property**.

**Example:**

-
Unit Type A has 3 units:

  -
2 units belong to Hotel 1

  -
1 unit belongs to Hotel 2

✅ In this case, all 3 units will be mapped to **Hotel 1** (majority property).

### ⚠️ Changes After Import (Reconfiguration of Units Across Properties)

If a unit type has already been successfully imported into PriceLabs, and **later changes are made in rezStream that affect property mapping**, this can lead to inconsistencies, if the split set up is not enabled for your account. 
![image](https://help.pricelabs.co/galleryDocuments/edbsn06125b4adbc8a58665fafa9b513c11c55e5510115abd1d6bd0f8f2d8a54e86842e1d9ad97b7fd62347db53df8ba02bc9?inline=true)

This is because the unit type has already been created and synced in PriceLabs, and changes to its underlying structure in rezStream are not re-evaluated automatically.

#### What should you do?

To reflect the updated configuration correctly, reach out to PriceLabs Support to enable split set up. After the set up is enabled, you will be able to review the prices for the concerned listings.

#### Important Notes

- If a unit within an already imported unit type is reassigned to a different property (e.g., moved from Hotel 1 to Hotel 2), and this change would alter the **majority property mapping**, **PriceLabs will not automatically update the existing unit type mapping. **This behavior is designed to maintain consistency in pricing and synchronization.

-
If your setup frequently includes shared unit types across properties, we recommend reviewing your configuration or contacting support for guidance.

#### Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-rezStream integration should run smoothly!
