---
title: "How to Integrate PriceLabs with OwnerRez"
permalink: "ownerrez"
article_id: "388498000006733135"
source: "https://help.pricelabs.co/portal/en/kb/articles/ownerrez"
category: "dynamic-pricing/integration/n-s"
updated: "2026-09-01"
created: "2019-09-20"
tags: "ownerrez, owner reservations"
---

# How to Integrate PriceLabs with OwnerRez

PriceLabs can send **daily rates, minimum stay, check in and check out for upto 720 days in advance. PriceLabs can also send Length of Stay (LOS) discounts if configured within PriceLabs.**

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

1. Please note that error can occur if gap night rules are configured on both PriceLabs and Ownerrez. Gap night rules should only be configured on one platform to avoid this.

## Step 1: Setting Up Rates & Location in OwnerRez

Before connecting OwnerRez to PriceLabs, ensure the following:

1. **Set Initial Rates
**
  1. Go to **Settings > Seasonal Rates** in OwnerRez.

  2. Add a nightly rate for **All Seasons** for each property.

2. **Enter Location Details
**
  1. Navigate to the Location tab for each property.

  2. Ensure latitude and longitude are set.
![image](https://help.pricelabs.co/galleryDocuments/edbsn362d9cd91178d49222c27114ee342735eb2f757da1cd90ef0696f30e84ca9547dbdcbf10192cd68e7a261fc80a5797df?inline=true)

## Step 2: Connecting OwnerRez to PriceLabs

1. Log in to PriceLabs.

2. Click **+ Add/Reconnect Listings**.

3. Select **OwnerRez** from the drop-down list.

4. Click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd59e0d3ce3f0f8f45fa331ff356a256a6e95271211fc8500d6553213f1af60d144cbab7108f1a1f2e1daace2838b3a99?inline=true)

## Step 3: Authorizing Connection in OwnerRez

1. You will be redirected to OwnerRez.

2. Click **Authorize** to confirm the connection.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0a4b39ef80f159543c57e061f4eb2b74188d4ca97e0e0a954704758c543e43b30c5a03ec5e4962bfdb052285aeb58fad?inline=true)
Your listings will now appear in PriceLabs.

## Step 4: Reviewing & Syncing Prices

1. Follow the [**Getting Started**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide) guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**S****ync Now**" to push updates immediately.
4. Check your OwnerRez account to verify updates

  1. Open Settings > Rates (under Pricing) > Spot Rates and filter by property to see all prices sent from PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf4b460afbbba45360272bed07d9334a93ac70231a141933af02d7949837c46479c7a4fa6038ac3619e2a5f220473fdbe?inline=true)

    1. Note: Spot rates do not appear in rate table widgets or the property overview page; only seasonal rates do.

  2. Use Tools > Rate Tester or Tools > Rate Checker to run test quotes and confirm the updated rates.

## Additional Setup Options

### Setting Up Length of Stay (LOS) Pricing in PriceLabs

### Refer to the Article here for details: [https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing)

### Once the discounts are setup in PriceLabs and the Price Sync is done either manual or automatic, the discounts will be displayed in Ownerrez.

### **View LOS discount in Ownerrez
**

### 1. Navigation: **Settings > Discounts**.

### 2. The **PriceLabs LOS discount** will be as shown below.

### ![image](https://help.pricelabs.co/galleryDocuments/edbsn0701210dc3cc22e3e7c2567042017da4479197fb4deff49b2dc65fa08d9fb75a92579c4b2a7daf110a3d706251a175b5?inline=true)

**Note: Premiums cannot be applied. The users should setup any Premiums as Surcharge within Ownerrez.**
### Check-in & Check-out Restrictions

You can set up Check-in & Check-out Restrictions directly in PriceLabs following this guide: [**Check-in & Check-out Feature**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature#Setting_Up_Check-InOut_Restrictions)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our [**Intro to PriceLabs Live Training**](https://hello.pricelabs.co/training/) for further insights.✅ With these steps, your PriceLabs-OwnerRez integration should run smoothly!
