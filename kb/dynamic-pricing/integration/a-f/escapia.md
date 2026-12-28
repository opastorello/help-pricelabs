---
title: "How to Integrate Pricelabs with Escapia"
permalink: "escapia"
article_id: "388498000060072753"
source: "https://help.pricelabs.co/portal/en/kb/articles/escapia"
category: "dynamic-pricing/integration/a-f"
updated: "2026-03-20"
created: "2022-02-11"
tags: "integration, escapia"
---

# How to Integrate Pricelabs with Escapia

PriceLabs can send **daily rates, minimum stay requirements, and check-in/check-out restrictions** to **Escapia listings** for up to **540 days in advance**. 

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before you start

1. PriceLabs only pulls in dates that fall within the property's active contract period. If future dates aren't showing, please check the owner contract date as it may need to be extended.

2. PriceLabs will automatically cap prices and set a safety maximum price at $50,000 USD because Escapia enforces a maximum nightly rate limit of $50,000 USD per listing.

## **Step 1: Set Up Your Escapia Account**

1.

**Email [partnersupport@homeawaysoftware.com](mailto:partnersupport@homeawaysoftware.com) and request them to add PriceLabs to the partner picker list for your account.**

2.

**Enable PriceLabs as a Partner
**

  - Log into **Escapia** and navigate to **Admin → Setup → EscapiaNET → Network Partners**.
  - Check the box for **PriceLabs.Inc** and click **"Save & Finish"**.

3.

**Distribute Units to PriceLabs**

  - Navigate to **Admin → Setup → EscapiaNET → Unit Distribution**.
  - Open the connection with **PriceLabs.Inc** and select the units you want to distribute.

4.

**Enable API Permissions**

  - Navigate to **Admin → Setup → Vrbo Software Partner**.
  - Click **"Manage Partner"** for **PriceLabs.Inc**.
  - Check the box for **Enable Partner** and enable the following permissions:
    - `getReservationById`
    - `getReservationByNumber`
    - `getReservationChanges`
    - `searchReservationSummaries`

  - Scroll down and **save your changes**.

5.
#### **Switching to Rates Manager in Escapia**

  - If your account is using **Advanced Pricing**, you must switch to **Rates Manager** to allow PriceLabs rates to sync.
  - Navigate to **Reservations → Setup → Reservations** and change the pricing engine to **Price Manager**.
  - Ensure **Global Rates Settings** are configured with a **minimum night stay and lead time** before switching to Rates Manager.

## **Step 2: Connecting Escapia to PriceLabs**

1. Log into **PriceLabs**.
2. Click **"Add Your Listings"** (if you have no listings) or **"Add/Reconnect Listings"** (if you already have listings).
3. Select **"PMS / Channel Manager"**, then search for **Escapia** from the dropdown menu.
4. Enter your **Escapia Agency ID** and **Primary Email** associated with your Escapia account.
  - **Finding Your Escapia Agency ID**: Click the **profile icon** in the top-right corner of Escapia.
![image](https://help.pricelabs.co/galleryDocuments/edbsne51bf9ee5b28bc946b49a10b20e9e881fa9b4a27b52b6380407209373a3a8872b7913d1b216b7b2ee746b8681b012214?inline=true)

  - **Finding Your Primary Email**: Navigate to **Escapia → Admin → Business**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn66246c65aa753ad7689dbb5fc64b930627525971b2eb80b62d258b18eb061741dd4c62d8176ab519eb792c8b4cbb0589?inline=true)

5. Click **"Connect"** to complete the integration.
![image](https://help.pricelabs.co/galleryDocuments/edbsne51bf9ee5b28bc946b49a10b20e9e881dd613c649f3227467e05fe7f6b61b95086ac284a999c78dcb17aa61c932a2402?inline=true)

## **Step 3: Reviewing & Syncing Prices**

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Escapia account to verify updates

Note: Escapia performs a unit validation test once per day, so newly added units may take up to 24 hours to appear in PriceLabs.

## Step 4: **Adding New Units to PriceLabs (Optional)**

If you have already imported your listings to PriceLabs but need to add **new listings**, complete the following in Escapia:

1. Navigate to **Admin → Setup → EscapiaNET → Unit Distribution**.
2. Open the **PriceLabs connection** and select the new unit.
3. Ensure the following requirements are met:

  1. **Rates Manager** pricing engine is enabled.

  2. At least **one rate is set** for the next year.

  3. **Bathroom information** is updated.

  4. **Listing Readiness Report** status is **Pass**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8d6cd471342d6c7047599ca7d8ea2d13d9336005c269b683a2ec8e3f85687377d4d683612b07358e6bad4cd135ae8834?inline=true)

4. In PriceLabs, click **"Add/Reconnect Listings"**, select **Escapia**, and re-enter your account credentials.
**
## **Troubleshooting Common Issues**
**
### **Minimum Stay Restrictions in Escapia
**
**
1. Escapia limits **minimum stay settings to a maximum of 98 days**.

2. If your minimum stay exceeds **98 days**, the sync will fail.

3. If **no minimum stay settings are set in PriceLabs**, Escapia will use the default **Global Rates Settings**.
******
### **Missing Base Rates / No Rates in Escapia
**
**Cause:** The **new Rates Manager** in Escapia does not have any rates set.
**Solution:**
1. Go to **Rates → Global Rates Settings** in Escapia and enter a **default minimum night stay** and **lead time**.
2. Navigate to **Rates → Rates Manager** and click **"Populate Your Rates"**.
3. In **PriceLabs**, refresh the page and click **"Review Prices"** for the affected listing.

### Nightly Rate Over $50,000 USD not being applied

Escapia enforces a maximum nightly rate limit of $50,000 USD per listing.
If PriceLabs calculates a price higher than this limit, Escapia will reject the update and the price will not be applied to the calendar. To prevent sync issues, PriceLabs will automatically cap prices at $50,000 USD when sending updates to Escapia.
If you expect prices to approach this limit, we recommend reviewing your minimum/maximum price settings or pricing rules in PriceLabs to ensure values remain within Escapia’s supported range.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Escapia integration should run smoothly!
