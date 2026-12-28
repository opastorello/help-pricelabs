---
title: "How to Integrate PriceLabs with Channex"
permalink: "how-to-integrate-pricelabs-with-channex"
article_id: "388498000098687169"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-channex"
category: "dynamic-pricing/integration/a-f"
updated: "2025-12-15"
created: "2022-11-23"
tags: "pms integration, channex, integrations"
---

# How to Integrate PriceLabs with Channex

PriceLabs can update **dynamic rates, minimum stay settings, and check-in/check-out restrictions** to **Channex** for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

1. PriceLabs only supports **perRoom type prices** and does not support **occupancy**/**perPerson prices**.
2. The API Key feature in Channex is not enabled by default for all users. Before you start, **ensure that you already have an ******active subscription**** in Channex. If you already have an active subscription but don’t see the option, try refreshing your browser or logging out and back in.

3. When both PriceLabs and anothet PMS is sending prices to Channex, the PMS will override prices pushed by PriceLabs. If you are using PriceLabs, do **NOT** update prices in Channex via the PMS.

4. PriceLabs does not receive direct bookings from Channex via API. To add direct booking information, please upload them  via CSV following [**Upload Reservations Using CSV in Portfolio Analytics**](https://help.pricelabs.co/portal/en/kb/articles/upload-reservations-using-csv-in-portfolio-analytics#How_to_Upload_Reservations).

## **Step 1: Create an API Key in Channex**

1. Log into your Channex account.
2. In the **[User Profile](https://app.channex.io/user_profile)**, find the **API Keys** section and click **Create new API Key.**
![image](https://help.pricelabs.co/galleryDocuments/edbsn13a897256d6578b6d8d14c1df43d8b7e1bfa6fcb8bc5c987f95958d93e37f5a26a919ff8bf1cf25ae08bfa1e72c8e1db?inline=true)

3. Enter a Title for the key.

4. Check or uncheck **Access to all Properties**
  1. If you want to connect **all** your **Channex properties** with PriceLabs, check the **Access to all Properties** box. Proceed to 5.

  2. If you want to connect **only selected properties**, uncheck **"Access to all Properties"** and manually select the properties to link with PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn672c02b75bba130b0389778fec83276396bf25949d68d8b23cc1ba4696d8ead2283f45f52b3cf9a67ce90a5239ed1e79?inline=true)

5. Click **"Create"** to finalize the API Key.
![image](https://help.pricelabs.co/galleryDocuments/edbsn272e5896297afa722c8012ebd9f13ded0078050589747500f439f64e46787dc89ee76c6c89fe8124a678832353c5dc2f?inline=true)

The API Key will **only be shown once.** Be sure to **copy and store it safely**. If you lose it, you will need to generate a new one.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4cd7339f6e9fd969c57512e13b6911da026f97fb3e715902299d4d96abaa430d0666b30ef48e72f54f0fd7f02bd69662?inline=true)

## **Step 2: Import Your Channex Listings into PriceLabs**

1. **Log into** your **PriceLabs** account.
2. Click **"Add Your Listings"** on your PriceLabs dashboard.
3. Select **"Channex"** from the dropdown menu.
4. Paste the **API Key** you copied from **Channex** into the designated field.
5. Click **"Connect."
![image](https://help.pricelabs.co/galleryDocuments/edbsn190e8c280e7077da6aabb397bba11987ca05e5c535e38d5a0fa2e593a910d9ce8dd0bf2c0c59b100d5a7f3bcf661675d?inline=true)**

Your **Channex room types** will now be imported as **listings** in **PriceLabs**. You can now begin reviewing prices for these listings.

## **Step 3: ****Adjust Rate Plan Offsets**

**PriceLabs** updates **Parent rate plans** in **Channex** for each room type.

- A default rate plan is required for Channex listings.

- By default, PriceLabs selects the first imported rate plan as the default.

- Under **Rate Plan Customization** in PriceLabs [**Pricing Dashboard** ](https://app.pricelabs.co/pricing)→ **Review Prices**, you can change the rate plan as well as the additional options below anytime.
![image](https://help.pricelabs.co/galleryDocuments/edbsne4697c48ce3b45c5984a4a535b3a795efa665202db26b553e86cd8982af87695b06e1e12ce9e31253ae46b4796b89fda?inline=true)

### **Rate Plan Customization Options
**
**Offset Adjustments
**

In **Rate Plan Customization**, you can modify how PriceLabs adjusts rates for different rate plans. There are two types of adjustments:

- **Fixed Amount Adjustment**: Increases or decreases the rate by a set currency amount (e.g., $10 higher or lower than the base rate).
- **Percentage Adjustment**: Adjusts the rate based on a percentage (e.g., 5% higher or lower than the base rate).
**Update Type Options**

When updating rate plans, you can choose from three different update options:

- **"Price and Restrictions"**: Updates both **pricing and restrictions** (such as minimum stay settings).
- **"Price"**: Updates only the **daily rates**, without modifying restrictions.
- **"None"**: Skips updating that rate plan entirely.

![image](https://help.pricelabs.co/galleryDocuments/edbsn887e64b09dae27ff2c78932d33197697691261e9f07a8ec38f4cfdc8a9cd56fb83ff418910f20fe390e52d0540410e8d?inline=true)
## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Channex account to verify updates

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Channex integration should run smoothly!
