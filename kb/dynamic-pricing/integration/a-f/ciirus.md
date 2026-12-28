---
title: "How to Integrate PriceLabs with CiiRUS"
permalink: "ciirus"
article_id: "388498000006733159"
source: "https://help.pricelabs.co/portal/en/kb/articles/ciirus"
category: "dynamic-pricing/integration/a-f"
updated: "2026-08-03"
created: "2019-10-24"
tags: "pms integration, cirus"
---

# How to Integrate PriceLabs with CiiRUS

PriceLabs can send **dynamic rates, minimum stay requirements, and Check In/Check Out Restriction** to **CiiRUS**** **for up to **540 days in advance**.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## **Step 1: Prepare Your CiiRUS Account**

Before connecting, make sure:

1. Ensure that each listing in CiiRUS unique rate set with dates extending at least three years into the future. For a step by step guide, feel free to check: [**CiiRUS Create rates**](https://help.ciirus.com/en/articles/9807264-create-rates)
  1. If you need to create a new rate set, it’s best to have a **single date band** that covers all days for at least **three years**, with your high-season rate and minimum stay requirement, but no floor rate.

2. Contact [CiiRUS Technical Support](https://support.ciirus.com/hc/en-us/articles/360053502393-Contacting-the-CiiRUS-support-team) to request a connection with PriceLabs.

## **Step 2: Enable Properties for PriceLabs in CiiRUS**

1. Once CiiRUS Support confirms your account is ready, **log into CiiRUS**.
2. Go to **Connections → Inventory Share → Share Listings To Agents**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7a05346fbabad7c18cade63bf6ca72d869db804f05e147450e34d37f675cb5e78b704dd5f66847f35096c59a43c59e95?inline=true)

3. From the **Select Agent dropdown **menu, select **PriceLabs** as the agent.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4829be4f40f0949298231bae259ed8ee898b9c7dfd5e74d69e14616bbec3028288edce25869f52792b9b73a7f0edbb0a?inline=true)

4. Ensure you have the correct **rate set and description** assigned for the properties you want to enable.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb227fc6e427638e0a59fe9ec07ac12b07ecb3eb66469a8d77af2510f7c13b559ca4a297d7189a51b04f06526c9686098?inline=true)

5. Ensure that **"Use Nightly Floor Rates" is unchecked** (not selected).
![image](https://help.pricelabs.co/galleryDocuments/edbsnb227fc6e427638e0a59fe9ec07ac12b04f07e0fa055809d08c2c731ce0b1e4caece7e93a1333793d4578259148ace2e5?inline=true)

6. Scroll to the right and tick the checkbox for **"Enable Property"** to activate the connection.
![image](https://help.pricelabs.co/galleryDocuments/edbsn51ac652f67e5042e1901c8544f5de9865e59c38c2bad5db9381449fad4dc9392c9b1d9b7ba30f8c64e6cd51966a88e21?inline=true)

## **Step 3: Connect CiiRUS to PriceLabs**

1. Log into **PriceLabs**.
2. Click **"Add your listings"** (if you don’t have any listings yet) or **"Add/Reconnect Listings"** (if you already have listings).
3. Select **"PMS / Channel Manager"** and search for **CiiRUS** from the dropdown.
4. Enter your **CiiRUS ID** (found near your account name in CiiRUS).
![image](https://help.pricelabs.co/galleryDocuments/edbsn6f26107966e48ce6ea9d40e8382626f4642d1a7b1dae3515008c07c549226223ec2aa9867990af8de1b4a077c52294b0?inline=true)

5. Click **"Connect"** to import all enabled CiiRUS listings into PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1b6823fdceef23c45a080abe918cb35dbdcae49abc0b951852fd4041e08e228528cc45bdf168fa0d12b17f3afc4f4be8?inline=true)

## Step 4: Reviewing & Syncing Prices

1. Follow the [**Getting Started**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide) guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your CiiRUS account to verify updates

## **Additional Settings**

### How to set Floor rates/Nightly Wholesale Rates via PriceLabs
By default, PriceLabs updates Nightly Rate for your listings in Ciirus. If you wish to also update Floor rates/Nightly Wholesale Rates, it can be done by following the below steps: `
1. When you review prices for a Ciirus listing, you will see the **Rate Plan Customization** information in the right menu, click on '**Eye**' icon.
![image](https://help.pricelabs.co/galleryDocuments/edbsna53e77d654a68bdd8182c14e6b35ab0f218d15756bb0cae0aca11b5e83767aec8b13b2f5c654176d355710c02707b5db?inline=true)

You will see the below screen:
![image](https://help.pricelabs.co/galleryDocuments/edbsn5126671096a63aed39acf391340e55e4e43e63d076d0d3661c063d3df320f77cfaffb0fdb49d9bd3796eff83641f30a1?inline=true)

2. Floor rates will appear as a separate rate plan in this screen. You may use the below configurations to manage floor rates.

3. If you don't wish to update Floor rates, set 'Update Type' for floor rates as 'None'. This setting will be configured by default. If you wish to update Floor rates, then,

  1. If you wish to copy daily rates to floor rates, then set 'Update Type' for floor rates as 'Price' with Adjustment as 0.

  2. If you wish to update Floor rates with an adjustment on the daily rates, you can set 'Update Type' for floor rates as 'Price' with a fixed or percentage Adjustment.

## **Troubleshooting Common Issues**

### **Resolving Missing Rate Band Issues**

If you receive a notification about missing rate bands for a CiiRUS listing:

1. Add a **date band** with a **daily rate** covering at least **two years** and a **minimum stay of at least 1 night**.

2. Ensure the **rate set name is unique** for each property.

3. After making updates in CiiRUS, go to **PriceLabs → [Customizations Page](https://pricelabs.co/customization)** and click **"Sync Now"** to refresh data.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0b4e37bb36cbee1bbfbe11db3eb55605daccd1bac36250fe3985c9c438422fecc8130e4c9ddc40bbe7a58bc25d71b15b?inline=true)

### **Fixing "No Rate Rows Returned" Error**

If you see this error while reviewing prices for a new CiiRUS listing in PriceLabs:

1. Check that the **rate set in CiiRUS has valid date bands, nightly rates, and a minimum stay of at least 1 night**.
2. If no date bands exist, **add them** for dates extending at least two years ahead.
3. Return to **PriceLabs [Pricing Dashboard](https://app.pricelabs.co/pricing)** and click Review Prices again.

## Next Steps

1. Review pricing and rules regularly.

2. Join our [**Intro to PriceLabs Live Training** ](https://hello.pricelabs.co/training/#tab-training101)for further insights.

3. With these steps, your PriceLabs-CiiRUS integration should run smoothly!
