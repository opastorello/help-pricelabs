---
title: "How to Integrate PriceLabs with Woodoo"
permalink: "how-to-integrate-pricelabs-with-woodoo"
article_id: "388498000214915159"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-woodoo"
category: "dynamic-pricing/integration/t-z"
updated: "2025-12-19"
created: "2024-04-12"
tags: "wubook, woodoo"
---

# How to Integrate PriceLabs with Woodoo

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/****check-out restrictions** to Woodoo for up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Woodoo Account

1. Log in to your Woodoo account.

2. Navigate to **Rates **→ **Rooms **and set up a "**Default Availability**" has been set for **each room type**

![image](https://help.pricelabs.co/galleryDocuments/edbsn3f1e14d268e6a73f513c8613e00d682d9b101c123641e6adeff218ff3052a704cc618a0c90e978f991684f70b8117d5d?inline=true)

3. Click on your profile

![image](https://help.pricelabs.co/galleryDocuments/edbsn8ba9665e2aec2dcffe682e5c0dc5a286edb1e8b1385cb624351d001dfe0209258eee8c41f620812c3f35a300076d4185?inline=true)

4. Navigate to **Administration **→ **Properties **and copy the following:

  1. **Hotel ID
**
  2. **Latitude & Longitude**

![image](https://help.pricelabs.co/galleryDocuments/edbsn9f17310dabc5ea50c4bc15bb0d7f377cac2a268ed52d15f2643d5bc50015b9a0cb5fc813e873772f392b9596ff9c82da?inline=true)

5. Navigate to **Administration ****→ Information** and note your listing's **currency**

![image](https://help.pricelabs.co/galleryDocuments/edbsnaa0abd236e405abaa0016954ab938a4c0a2f1a6c4231939f7138afd3ffed35333d58eab7b1447839b85406b73215e295?inline=true)

6. Navigate to **Wired API**, locate the **API Key** section and click **COPY TOKEN**

![image](https://help.pricelabs.co/galleryDocuments/edbsne08df408dd954ccefd272cfe861e06c0d7f061c2ddcfb66f0990d6c4a92d2ea3d4441bac740dd7f4041040f679d5fd4b?inline=true)

## Step 2: Connecting Woodoo to PriceLabs

1. Log into PriceLabs.

2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Woodoo**" from the dropdown.

4. Enter your **Woodoo Hotel ID** and **API Key**, then choose your **Listing import currency**, then click **Connect
**
  1. Since **Woodoo APIs** don’t provide currency data, ensure the **import model currency** matches your **Woodoo rate plan currency**. To change the currency in PriceLabs, re-import with the new currency.

![image](https://help.pricelabs.co/galleryDocuments/edbsnd43ed7344671e1abde9753908e4acbe9e0146c3b7496ac5d7666d7962872b420680d23480b994df052bfda58ff244408?inline=true)

5. Once connected, your Woodoo listings will appear in your PriceLabs dashboard.

## Step 3: Update Listing Location in PriceLabs

**Woodoo API** does not provide listing locations during import. Follow these steps to update them:
1. Navigate to the **Dynamic Pricing** > [**Manage Listings**](https://pricelabs.co/mappings)
2. Click on the "**pencil**" icon under the **Location** column
3. Disable the toggle for **Allow PMS to import

![image](https://help.pricelabs.co/galleryDocuments/edbsne72b0941b9982ecf30eab0468ea7d3fe2105f7dbca9e4a13d8f0dc81e3ab1ae3437241aec6ff8dc28525d307dff11c7d?inline=true)

**
4. Move the marker on the map to the spot where you want your property to be, and the latitude and longitude of your property should change OR you can use the coordinates ([**latitude and longitude from Google Maps**](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs#Where_to_find_my_propertys_coordinates_Latitude_and_Longitude))
5. Once done, click "**Update Location**"

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Woodoo account to verify updates

## Rate Plan Offset Adjustments
PriceLabs calendar displays rates for **WuBook Parity Rate** by default. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.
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
✅ With these steps, your PriceLabs-Woodoo integration should run smoothly!
