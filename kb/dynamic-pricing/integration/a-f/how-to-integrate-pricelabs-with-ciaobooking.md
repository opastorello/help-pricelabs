---
title: "How to Integrate PriceLabs with Ciaobooking (now Smartpms)"
permalink: "how-to-integrate-pricelabs-with-ciaobooking"
article_id: "388498000219702029"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ciaobooking"
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-16"
created: "2024-05-03"
tags: "ciaobooking, ciao"
---

# How to Integrate PriceLabs with Ciaobooking (now Smartpms)

PriceLabs can send **rates, minimum stays, and check-in/check-out restrictions** to **Ciaobooking** (now Smartpms) for up to **540 days** in advance. 

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected..
## **Step 1: Prepare Your Ciaobooking Account
**

1. Log in to Smartpms (Ciaobooking)  with the main administrator account.

2. On the same browser, open the authorization link: [Smartpms-PriceLabs Authorization Link](https://pms.smartness.com/partner-access/link/8018b1db-f8fc-46d6-8216-7c0ece91363b)

3. Review the summary and click Approve access on the Authorize PriceLabs page. You will see that access has been granted.

4. After authorization, a dedicated API user is automatically created: both PriceLabs and the authorized subscription holder receive the user's credentials (email and password) via email.

## **Step 2: Connect Ciaobooking to PriceLabs
**

1. Log into your PriceLabs account.

2. Click **Add your listings** on the dashboard.

3. Select **Ciaobooking** from the dropdown menu.

4. Enter your Ciaobooking **User Name** and **Password **you received from step 1.

5. Click **Connect
![image](https://help.pricelabs.co/galleryDocuments/edbsn1b6823fdceef23c45a080abe918cb35d5e96a48b5816d990728cf78b75ce9d917bfea918f9d33767a507a726eff9e056?inline=true)**

💡 Each unit category type will be imported as a listing in PriceLabs, with the unit count representing the number of units attached to that category.

## ****Step 3: **Adjusting Rate Plan Offsets**

PriceLabs updates all rate plans in Ciaobooking for each unit category type.

- A **default rate plan** is required for each property.
- By default, the first imported rate plan will be selected.
- You can change this anytime in the **Rate Plan Customization** section in PriceLabs.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsne4697c48ce3b45c5984a4a535b3a795efa665202db26b553e86cd8982af87695b06e1e12ce9e31253ae46b4796b89fda?inline=true)

### **Rate Plan Customization Options
**
**Offset Adjustments**
In Rate Plan Customization, you can modify how PriceLabs adjusts rates for different rate plans. There are two types of adjustments:

1. Fixed Amount Adjustment: Increases or decreases the rate by a set currency amount (e.g., $10 higher or lower than the base rate).

2. Percentage Adjustment: Adjusts the rate based on a percentage (e.g., 5% higher or lower than the base rate).

**Update Type Options**
When updating rate plans, you can choose from three different update options:

1. "Price and Restrictions": Updates both pricing and restrictions (such as minimum stay settings).

2. "Price": Updates only the daily rates, without modifying restrictions.

3. "None": Skips updating that rate plan entirely.

**![image](https://help.pricelabs.co/galleryDocuments/edbsn51ac652f67e5042e1901c8544f5de986e61440f7a48715be5732afc0d3f5076ee6dd8b429b5766ec7f5227d286e6423e?inline=true)
**
**Important Notes:
**
1. All rate plans, including linked ones, will be imported.

2. If a rate plan is linked, its prices and restrictions will be based on its Parent plan, even if PriceLabs pushes updates.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9ab8cc1ca3ccc17f9c4058f3eea67a46ba882049092d462632c5b976a91f2c5c8b12cbdb2ea81a9168aa4eb253b07425?inline=true)

3. PriceLabs will only push rates for plans with "Normal Price" in the Price per guest configuration. Prices for other guest counts will follow the set values or remain unchanged if set to 0.
![image](https://help.pricelabs.co/galleryDocuments/edbsn13383d3b969763dafe3658da31bd5203569bb11015a17e6c5dc646f75686ceac90c868018e00905a69b656ff974883e3?inline=true)

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Ciaobooking account to verify updates

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Ciaobooking integration should run smoothly!
