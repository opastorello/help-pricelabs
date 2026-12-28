---
title: "How to Integrate PriceLabs with GuestWisely (formerly 365Villas)"
permalink: "365villas"
article_id: "388498000006733055"
source: "https://help.pricelabs.co/portal/en/kb/articles/365villas"
category: "dynamic-pricing/integration/g-m"
updated: "2025-12-19"
created: "2019-07-12"
tags: "pms integration, 365villas"
---

# How to Integrate PriceLabs with GuestWisely (formerly 365Villas)

PriceLabs can send **daily rates, minimum stay requirements, weekly and monthly discounts, and check-in/check-out restrictions** to **GuestWisely** for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

- If **no minimum stay** is pushed from PriceLabs, GuestWisely will **default to a 1-night minimum stay**. 
- Any settings, including [**Check-in/check-out settings**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature), must be enabled in GuestWisely. If they are not, PriceLabs will **not be able to push these details**.

- **[Weekly and monthly discounts](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount)** must be set in PriceLabs. Any existing discounts in GuestWisely will be **overwritten** with each sync. Weekly and monthly pricing set in PriceLabs is **only sent to ****GuestWisely ****integrated websites **. Extended stay pricing is **not sent** through the channel manager.

## Step 1: Prepare Your GuestWisely Account

1. Log in to your **GuestWisely **account.
2. Navigate to **Account Settings** on the left side.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2b5f40cb217a42d0f78bddec794cfe0d18c33124f460a81c838fbbd8d6438493d7910c858bdbaf848c1d9118b01d24cc?inline=true)

3. Go to the **API & Integrations** section.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8e70c85ce3fab96b75a89c4c62f2163d78655bf0906f0fda424118e01ffd932f40978f6356d0f79b2d06c32b3d588f91?inline=true)
4. Select PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec1b92599e653a603242ae570d1e6bca4d9d2195595113bffa3bbb87e244d985f82fee0445d042233c75e039de3f2f5d?inline=true).

5. Scroll down and copy your **API Key** and **Token**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923aa69906ffc1b2a9f404eb0bb60d10b019d25e8a60a58c5939bd9f239d01c9870f?inline=true)

## Step 2: Connecting GuestWisely to PriceLabs

1. Log in to your **PriceLabs** account.
2. Click **"Add your listings"** (if you have no listings) or **"Add/Reconnect Listings"** (if you already have listings).
3. Under **"PMS / Channel Manager,"** select **GuestWisely **from the dropdown menu.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4e4ff9c3115842480057749f9d448c6cf0667422906617e8b40a326c6728197975884f979b3b1194c4f8c91e035c4814?inline=true)

4. Enter your **API Key** and **Pass**, then click **"Connect"**.
5. (Optional) If you want to import **GuestWisely ****internal names as nicknames** in PriceLabs:
  - Check the box **"Use ****GuestWisely ****Nicknames" **
  - Enter the **Owner Token** from your GuestWisely account. (Find this under **API & Integrations → PriceLabs** in GuestWisely.)

## Step 3: Setting Up the Minimum Stay Rules

1. Once your listings are imported to PriceLabs, click **Review Prices** from the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**. 
**![image](https://help.pricelabs.co/galleryDocuments/edbsnfbff16cfb99224d9f922b8b184b62552ac940c174c14cb6931dc0312e33bf267d6ed8f7248f2c9466d6c1d4853e5b3d5?inline=true)**
2. Click Edit in Customizations and set up your minimum stay rules.
**![image](https://help.pricelabs.co/galleryDocuments/edbsn2b5f40cb217a42d0f78bddec794cfe0d696f3fdd733593b397408ef0b92bef7af7090f7b905505e7d743223af8fd7ed2?inline=true)
**You can find a detailed step by step guide here: [**Setting Dynamic Minimum Stay Restrictions in PriceLabs**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights#How_to_Set_Minimum_Stay_Restrictions)

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to finish setting up your listings and sync rates. Then, head over to the **Rates Management **page in **GuestWisely **to verify updates.
![image](https://help.pricelabs.co/galleryDocuments/edbsn44feb734e3d3dd53562260041ccc6a81ac95c6270c1998f2611767c2fb8b95c1883245e1fa7e94c73866ef8aba8dd47f?inline=true)

2. Your **PriceLabs rates** will appear in GuestWisely as shown in the example below.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfbff16cfb99224d9f922b8b184b62552d4f86cd8bf9892aed07149a54461bcb52df2f2cdfcb0661a5ecc445235201074?inline=true)

3. **Double-check your settings** in GuestWisely, ensuring that check-in, check-out, and other restrictions are enabled for PriceLabs to push them.

## Step 5: Setting up Check-in/check-out settings and Weekly and monthly discounts (Optional)

1. These steps are optional. However, if you do wish to set them up, they have to be set up in PriceLabs. Otherwise, they will not sync properly.

2. You can follow the step by step guides here:

  1. [**Check-in/check-out settings**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature)

  2. **[Weekly and monthly discounts](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount)**

## Troubleshooting Common Issues

- **Prices are not updating in ****GuestWisely**: This may happen if the API key or token is incorrect. Double-check your credentials and re-enter them in PriceLabs.
- **Minimum stay is not correct**: If no minimum stay is pushed from PriceLabs, GuestWisely defaults to a 1-night minimum stay. Be sure to set the correct minimum stay in PriceLabs.
- **Check-in/check-out rules are not syncing**: PriceLabs can only push these rules if they are enabled in GuestWisely. Make sure to activate them in your GuestWisely settings.

---

## Next Steps

✅ Review your pricing and rules regularly.
✅ Join our [**Intro to PriceLabs Live Training** ](https://hello.pricelabs.co/training/#tab-training101)for further insights.
✅ With these steps, your PriceLabs-GuestWisely integration should run smoothly!
