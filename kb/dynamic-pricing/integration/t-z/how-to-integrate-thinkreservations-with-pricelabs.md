---
title: "How to Integrate PriceLabs with ThinkReservations"
permalink: "how-to-integrate-thinkreservations-with-pricelabs"
article_id: "388498000535331520"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-thinkreservations-with-pricelabs"
category: "dynamic-pricing/integration/t-z"
updated: "2026-11-20"
created: "2026-05-21"
tags: "thinkreservations"
---

# How to Integrate PriceLabs with ThinkReservations

PriceLabs can send **daily rates, minimum stay requirements and check-in/check-out restrictions** to ThinkReservations for dates up to 730 days in advance.

## Before You Start

1. Before proceeding with the integration, keep the following in mind:

  1. Prices can only be updated for the base rate types by PriceLabs

2. Before connecting any rate type in ThinkReservations with PriceLabs, you need to [remove any Yield Management Plans ](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-thinkreservations-with-pricelabs#Removing_Yield_Management_Plans_1)that may be associated with that rate type in TR.

## Step 1: Setup in ThinkReservations

1. Log in to your **ThinkReservations **account

2. Set up a **Base Rate type and connect the listing(s) **you wish to import to PriceLabs**.** Only base rate types can be imported from ThinkReservations
3. Set **initial rates for all properties in ThinkReservations**
  1. Click on the ThinkReservations icon on top left and click on settings
![image](https://help.pricelabs.co/galleryDocuments/edbsna670daa1f5540ae03a63e7ff751e66ccefd79b67fdf5433ceddb7ecfab79aedddb27a21b17a3b4dfa6087628433b1f0b?inline=true)

  2. Navigate to **Room Configuration** on the left panel and click on **Rate Type**
![image](https://help.pricelabs.co/galleryDocuments/edbsn1abe9273e72c845fea1e1497deaae3b1aa564aa5ac6ab1e050da00fb922e36aad2674514200c7e60a7fd1626cff759a7?inline=true)

  3. Click on New and in the details tab, under Pricing choose **Set rates and restrictions manually
![image](https://help.pricelabs.co/galleryDocuments/edbsn7151e983c5992a2a58a4f2b6a2d0ce33b653731c84f0b24da297401e6f7efab586aecac9623d77b5525fd6b62c38e126?inline=true)

**
  4. Access the **Rates & Restrictions** tab, Click on Modify. Choose the date range and the room types for which base rate is set![image](https://help.pricelabs.co/galleryDocuments/edbsnb1f1ca4adb307c9b327c06b4be39f0505d886b28b0248e3796850a19ced717a9211e7dd1673047c02123076c9cad883f?inline=true)

  5. Choose Price -> Set to and set the price and click on save
![image](https://help.pricelabs.co/galleryDocuments/edbsna670daa1f5540ae03a63e7ff751e66cc6d6f9db4daf66ac3aa31c6fc4d441b442c1ff9ce9f2c789a2c961f3ac1631da8?inline=true)

![Alert](https://static.zohocdn.com/zoho-desk-editor/static/images/exclamation.png/)To prevent data loss, always mirror your **minimum stay** and **check-in/check-out restriction** in **PriceLabs** as well if they are configured in **ThinkReservations**. This ensures your customized settings are protected and not accidentally **overridden** by automated updates.

## Step 2: Connect with ThinkReservations

1. Log in to PriceLabs.

2. Click **+ Add/Re-import Listings**.

3. Select **ThinkReservations** from the drop-down list and click **Connect with ThinkReservations**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfa253ba285b4e8979daff8edb466c0a3d4b18dd3a8ecdd076da6c6a07627245ee9fad75d3123db99e267df4c7f9b65b2?inline=true)

4. You will be redirected to ThinkReservations login page.

5. Once you login, your properties will be pulled into PriceLabs.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates or click "**Sync Now**" to push updates immediately.

4. Check your ThinkReservations account to verify updates

  1. Your PriceLabs rates will appear in the Calendar as shown below
![image](https://help.pricelabs.co/galleryDocuments/edbsnac3312c8e9a08271a5de70c84e94dda9982a16242975db6601cb3e64ec3750cd6fb2731eab490c712e2fbe26b0c4a8af?inline=true)

To ensure ThinkReservations does not automatically relax minimum stay if it is not met, kindly navigate to Rate plans → Details and check "*Do not automatically relax minimum nights when they cannot be met*"

## ![image](https://help.pricelabs.co/galleryDocuments/edbsnb6cc9d6ba4cb722cd6acff240459c4043c8c9ad95af3893b46ea46508d06c09ac0551cc4a427827f4a0999566538d42c?inline=true)

## **Removing Yield Management Plans **

1. Log in to your **ThinkReservations **account, click the **ThinkReservations icon** on the top left and select **Settings**.

2. In the left panel, scroll to **Room Configuration** and click **Rate Types**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf843f6e973e19fcc65a2028bbff58ab417f374d2439fcb2a140db371d0da59f0272e0dc9aedd9e7ccf9b0b98804c3cbe?inline=true)

3. The Rate Types list opens. Click the relevant rate type you want to review (for example, Best Available Rate).

4. Scroll to the Yield Management Plans section of the rate type

5. If there is a Yield Management Plan already attached, click the X button next to the drop-down.
![image](https://help.pricelabs.co/galleryDocuments/edbsn154e69e199510c9dc4490916f7b85e6a073190f2c8601b767b470d9e6110e40f4c1a25eca4244ba5fd8cdeac06a50cb6?inline=true)

6. Click **Save**.

## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in ThinkReservations for a given property. A **default rate plan** is required for your ThinkReservations property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen
![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)

3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage** to the rate plans. There are 3 options under **'Update Type'**:
  - **Price and Restrictions**: Updates both the price and restrictions for the rate plan.
  - **Price**: Updates only the daily price.
  - **None**: Skips the rate plan entirely.
![image](https://help.pricelabs.co/galleryDocuments/edbsn254f8444edab8d6f0aa481b3aca8a0f76e8938cfa4cfb9d6b9630bc6558adbad97b7b9590eafe4c7426cfe19d31f28b4?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.

![Info](https://static.zohocdn.com/zoho-desk-editor/static/images/info.png/)If a new rate type is added after the listing is connect to PriceLabs, click on + Add/Reconnect Listings to reconnect the listing. This newly imported rate plan will by default have the "Update type" as None under rate plan customization
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-ThinkReservations integration should run smoothly!
