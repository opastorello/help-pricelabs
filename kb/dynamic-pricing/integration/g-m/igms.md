---
title: "How to Integrate PriceLabs with iGMS"
permalink: "igms"
article_id: "388498000024891001"
source: "https://help.pricelabs.co/portal/en/kb/articles/igms"
category: "dynamic-pricing/integration/g-m"
updated: "2026-07-23"
created: "2020-12-14"
---

# How to Integrate PriceLabs with iGMS

PriceLabs can send daily rates and minimum stay requirements to iGMS for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. Once **PriceLabs** is connected, **iGMS last-minute discounts, minimum stay, gap filler, and pricing fluctuation options** are disabled.

2. Listings under 1 account in iGMS cannot be split into multiple PriceLabs accounts

## Step 1: Prepare Your iGMS Account

1. Log in to your iGMS account.

2. Merge **same-property listings** in iGMS so that each property appears as a **single listing** in PriceLabs, rather than separate listings for each connected channel.

3. Navigate to **Accounts & Listings**

  1. Ensure your listing has the **[correct geographical location](https://www.igms.com/help/knowledge-base/how-do-i-set-up-my-property/#:~:text=2.%20Set%20Up,and%20vice%20versa.)** set.

    1. Access your property and go to the **General **tab
    2. Click on the Address field and ensure you have the correct property address, then click **Apply**

  2. Set a **Base Rate** for your listing

    1. Go to the **Pricing **tab

    2. Under **Pricing & Minimum Nights**, set a **Base Price
**
    3. Click **Save**

![image](https://help.pricelabs.co/galleryDocuments/edbsnf6302a0fdcb156f92233d67525ca41767ec48976f5e07fe62221039ae7724000d495f27456469580408d32b7d30a154d?inline=true)

  3. Repeat Steps a & b for all properties you wish to import to PriceLabs

## Step 2: Connecting iGMS to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **iGMS **from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsn4a1d3f70e2626eb0e2530ec8ca5f77205219345dd7b0ba9fe6cbda89f9d1cddb1b26f9e27391129f3083104d7f1b7ff8?inline=true)

4. Click "**Connect with ****iGMS **" and you will be redirected to the iGMS login page. Log in to your iGMS account and **approve the connection** by clicking "**Allow**"

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=mhsj2c58d10a116bc45f7878415ac7b9f40b9)

5. Once connected, your iGMS listings will appear in your PriceLabs dashboard

## **Step 3: Connect & Setup in iGMS**

1. Log in to your iGMS account

2. Navigate to **Accounts & Listings** and access your property and go to the **Pricing** tab
3. Under the **Smart Pricing** section, select **PriceLabs **then click **Save **to ensure your rates will appear in iGMS

![image](https://help.pricelabs.co/galleryDocuments/edbsn87349fc111a5c60a12a0a77b8ee6fbc2f7118e6f43701a0cc5485cfbb193e75aab2b0e0e3c58721554ac36f66c48df98?inline=true)

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your iGMS account to verify updates.

## Troubleshooting Common Issues

### PriceLabs Toggle Turned OFF

If you manually update rates in the iGMS booking calendar, the PriceLabs toggle will automatically turn off for that date, preventing future updates during the next sync. To resume syncing rates from PriceLabs, manually turn the toggle back on in iGMS for the affected dates. Here's how:

1. Log in to your iGMS account

2. Access your listing's **Booking Calendar**

3. **Select the days** where PriceLabs is turned OFF, then **turn ON the PriceLabs** toggle
![image](https://help.pricelabs.co/galleryDocuments/edbsn95db29c2ac0eeafbec14d27cfb5889a295c5e03f2eecbbedbc330a0073def6af460fbc812e34c7fe2dd0bc82279a5875?inline=true)

### Location errors
The location of a listing is managed in iGMS, and PriceLabs simply pulls this information from the PMS. To set up or update the location, follow these steps:

1. Access your property and go to the **General **tab

2. Click on the **Address field** and ensure you have the correct property address, then click **Apply**

3. Once done, follow the steps in "[Step 2: Connecting iGMS to PriceLabs](https://help.pricelabs.co/portal/en/kb/articles/igms#Step_2_Connecting_iGMS_to_PriceLabs)" to reconnect your iGMS account to PriceLabs to refresh the location details.

This will not duplicate listings but will ensure the most up-to-date information is retrieved.

### Merged listing error 

 e.g. iGMS message: “***Property f79e7f23-d626-4a..... has been merged into 1139094692086...... Please re-sync the list of user's properties**”*—this error is received when there is a new platform added in iGMS causing the listing ID to change. This could also happen whenever you modify the listings in iGMS.

To resolve this, you will have to:

1. Follow the steps in "**Step 2: Connecting iGMS to PriceLabs**" to reconnect your iGMS account to PriceLabs
2. Map the **new listing as a child** to the existing listing to copy all customizations from the old listing.
3. Unmap the listings once the settings are successfully copied.
4. Turn **OFF **the "**Sync Prices**" toggle for the old listing and **ON **for the new listing.
5. Delete the old listing by following these steps: [How to delete listings?](https://help.pricelabs.co/portal/en/kb/articles/remove-listing)

### Incorrect Bedroom Count
To ensure the correct **bedroom count** appears in **PriceLabs**, set the **Airbnb listing** (not Vrbo or Booking.com) as the **head of the property group** in **iGMS**.

### Calendar is Available in iGMS But Blocked in PriceLabs
If your calendar is showing as available in iGMS but blocked in PriceLabs this can occur if the listing is "unpublished" in Airbnb. Please ensure that the listing is available in Airbnb.
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-iGMS integration should run smoothly!
