---
title: "Mapping Listings From Different Channels"
permalink: "mapping-listings"
article_id: "388498000006733087"
source: "https://help.pricelabs.co/portal/en/kb/articles/mapping-listings"
category: "dynamic-pricing/manage-listings"
updated: "2026-12-15"
created: "2019-07-30"
tags: "unmapping, mapping, unmap, child listing, parent listing"
---

# Mapping Listings From Different Channels

Mapping listings is useful when the same property is listed on multiple booking channels (e.g., Airbnb and Vrbo) or Property Management Systems. It helps maintain rate parity, reduces effort by automatically applying changes from the parent listing to child listings, and prevents double billing.

## **Before You Start**

Before mapping your listings, keep the following in mind:

- When mapping listings from different channels, the listings must be in the **same location** coordinates.
- We highly recommend to only map listings with same bedroom count because the child listings inherit neighborhood data from the parent. This means that your prices will adjust following the trend of listings with the same bedroom count as the parent listing.

  - This option for mapping is used to ensure parity for the same listing posted in different channels. This is used to copy the set up from the parent listing to the child listing. If the listings to be mapped are not the same property or have different prices/customizations/setups, mapping is not recommended.

- If the listings to be mapped does not have the same currency (for example: the parent listing is in USD and the child listing is in EUR), you will need to ensure that the necessary adjustments are made to account for the currency such as adjusting the base price or setting up [pricing offset](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings) set at group/account level. PriceLabs does not do currency conversion.
- Enable the **"Sync Prices"** toggle for both parent and child listings to ensure that both are receiving the updated prices.

- If a parent listing sync is turned off and child listing sync is on , then child listing will be treated as Parent listing and will be charged accordingly.

## **Benefits of Mapping Listings**

- **Ensures Rate Parity**: Ensures all listings for the same property maintain the same rates and updates.
- **Simplifies Pricing Management**: Adjusting prices or customizations at the parent level updates all child listings.
- **Reduces Billing Rates**: Mapped listings are eligible for lower pricing. Child listings from a different PMS/OTA are charged **$1/month per child listing**. 

## Methods for Mapping Listings 

### **Mapping via Manage Listings
**

- Navigate to **Dynamic Pricing **→** [Manage Listings](https://pricelabs.co/mappings)**.
- Click the **Map Listings** button.
- Select the **Parent Listing** from the dropdown.
- Select the **Child Listings**.
- If applicable, check or uncheck the boxes for your preferred [additional option](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings-within-the-channels-same-pms-mapping#Mapping_via_Multi-Calendar:~:text=%C2%A0to%20complete.-,Additional%20Options%20When%20Mapping,-When%20mapping%2C%20you).
- Click **Map Listings** to complete

![image](https://help.pricelabs.co/galleryDocuments/edbsn6bb95446b60702a2ec84e8cb4761d833b8580a32adad661c8b7666673d97c77f3733e70f5c5842bf955582076893eed8?inline=true)

### **Mapping via Pricing Dashboard
**

- From the** **[**Pricing Dashboard** page](https://pricelabs.co/pricing)
- Click the map listings ![image](https://help.pricelabs.co/galleryDocuments/edbsnb7dc1106886f617ca519a4d85c8724cb19472e2f42b0ce2e36f825ab7958d5678cbd5097cd76d3438c2b72163645cade?inline=true)  button 

- Select the **Parent Listing** from the dropdown

- Select your **Child Listings** from the dropdown
- If applicable, check or uncheck the boxes for your preferred [additional option](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings-within-the-channels-same-pms-mapping#Mapping_via_Multi-Calendar:~:text=%C2%A0to%20complete.-,Additional%20Options%20When%20Mapping,-When%20mapping%2C%20you).
- Click **Map Listings** to complete.

![image](https://help.pricelabs.co/galleryDocuments/edbsnd38f9e39e22267a988b73d300d88ff4c366828f4ce06ed6051cf4d79247a630fa1e7d16854e075a55b7df76f56330b4e?inline=true)

### **Mapping via Multi Calendar
**

- From the** **[**Multi Calendar** page](https://pricelabs.co/multicalendar)
- Click the map listings ![image](https://help.pricelabs.co/galleryDocuments/edbsnb7dc1106886f617ca519a4d85c8724cb19472e2f42b0ce2e36f825ab7958d5678cbd5097cd76d3438c2b72163645cade?inline=true) button 

- Select the **Parent Listing** from the dropdown

- Select your **Child Listings** from the dropdown

- If applicable, check or uncheck the boxes for your preferred [additional option](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings-within-the-channels-same-pms-mapping#Mapping_via_Multi-Calendar:~:text=%C2%A0to%20complete.-,Additional%20Options%20When%20Mapping,-When%20mapping%2C%20you).
- Click **Map Listings** to complete.

![image](https://help.pricelabs.co/galleryDocuments/edbsna1ae03e7434451fdbcb64143fc828318729c8f7f0889c8a81737f3d737d50aaca555fc67816272d2a0e7d9b03f16ed89?inline=true)

### **Additional Options When Mapping
**
When mapping, you can choose to apply the parent listing’s:
1. Minimum, Base, and Maximum Prices
2. Listing-level customizations and Date-specific overrides
3. Group/Sub-group assignments
4. Merge parent's Notes and Reminders with child's

**![image](https://help.pricelabs.co/galleryDocuments/edbsn2d5cfea4ce1de8493978e312c26fa234eb644185c6a39a71116f00f05dd456006034363fb413331d5744ba49c6546197?inline=true)**

### **Identifying Mapped Listings
**
Depending on what page you are in, you can identify which listings are mapped, and if they are the parent or child listing.

1. In the **Manage Listings**: You will find the listings under the Mapped Listings tab. Parent listings will have an indicator over the listing names and all listings without the indicator below it are the child listings.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsn9dd25bbfa7a449c13ab8b4b75c3d29f5801e7ea8130c0ddd2b4401a292e4fcd74567a1f3aa2965f91ec228149609e9ae?inline=true)

2. In the **Pricing Dashboard**: Both parent and child listings will have an indicator over the listing name.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsndc24a6ccc9838f194eb4b4cceba1ea8a91fe7c8723d692471135b0dd6571ad9d5f310278cc5f5e2ef27c8f7a7a05fe41?inline=true)

3. In the **Multi Calendar**: Both parent and child listings will have an indicator over the listing name.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsnbac16de99f3149e6943b5a6f61adacc29e8336e24a5089c0c4d1f85dad9f9f71ee4811a762a8906c62c3f489279ca5f6?inline=true)

## Unmapping Listings

Once listings are mapped, you can always unmap it.

1. Navigate to **Dynamic Pricing > [Manage Listings](https://pricelabs.co/mappings)**

2. Go to the **Mapped Listings** tab

3. Click the "**Unmap**" button on the child listing of the mapped listings you want to unmap

![image](https://help.pricelabs.co/galleryDocuments/edbsn6cc6d412572a1563ae8c26a4c04c5c93b07d557a2fd953a304015dc65ea2c2dda03cbe8149e10642ddc0ea259772810b?inline=true)

## Updating the Parent Listing

When you make changes to the parent listings, you will have the option to copy it to the child listings. Kindly ensure that the following checkbox are ticked to ensure that the changes are copied to the child.

1. **Adjusting Base, Min, or Max Prices****
**![image](https://help.pricelabs.co/galleryDocuments/edbsn2ac20ed79091e4ed36eb5713ddc9eea42eef8b8d7b0d62ea16724163edf65a5738d21f3b626566a7b4e201afeb77ec65?inline=true)
2. **Adjusting Customizations

**
3. **Date-Specific Overrides
![image](https://help.pricelabs.co/galleryDocuments/edbsn2854d7215edf9f46aca0b1b7c3d008ff68a97077d01f57e0eae4e5a4a9009c99433ba41137cd9240e2d9ea0e0a06a69b?inline=true)**
![Notes](https://static.zohocdn.com/zoho-desk-editor/static/images/file.png/)**All Copy to Child Listings checkboxes are ticked by default every time you update the parent listing**. If you don’t want settings to copy, make sure to untick the checkboxes whenever you save the changes.
## **Managing Channel-Specific Commissions
**
If you are syncing listings across platforms with different commission structures (e.g., Airbnb vs. Vrbo), you can use **Pricing Offset **Customization at the **Account Level** in the Customizations Page. By default, all parent customizations are copied to the child listing. Setting the Pricing Offset Customization at the Account Level ensures that the Pricing Offset will NOT be **overwritten or removed** when updating parent customizations.

Steps:

1. Navigate to the **Dynamic Pricing** → **[Customizations](https://pricelabs.co/customization)**.
2. Go to the **Account **tab
3. Click **Edit **across the account of the listing/s you want to set apply Pricing Offset.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7bb7e5c76fd29a2eef1b696d83f672131ac967cb34b25a78b1ead0b9880bbdf74ea9e20c92cb6b46351862539f67c348?inline=true)
4. Click **All Customization** → **Pricing Offset**.

5. Enable the toggle for **Pricing Offset**.

6. Enter your preferred set up and click **Save Changes**.

You can also check here: [**Pricing Offset**](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings)
## Managing Pricing Offsets When Copying Customizations

If either the parent or the child listing has Pricing Offset customization enabled, you can choose whether Pricing Offsets are included when editing and copying customizations from a parent listing to child listings.

**Steps:**

1. After you make the changes in the parent listing.
2. Ensure **Copy to Child** is selected.
3. If Pricing Offsets are enabled on the parent or child listing, an **Include Offsets** checkbox will appear.
4. Tick **Include Offsets **only if you want to copy Pricing Offsets to child listings.
5. Click **Save Changes** and confirm it in the confirmation window.
![image](https://help.pricelabs.co/galleryDocuments/edbsn32dace7e5e8c9c1eef3fcde40c004bf841dc33c93ccbce6efddd9ddacbddef30d4ee1a5f06fe5b1d13364e8f01e5b587?inline=true)

**Important:**

- **Include Offsets** is unchecked by default, so existing Pricing Offsets on child listings won't be overwritten unless you choose to include them.
- If you select **Include Offsets**, a confirmation message will appear before changes are applied.
- If you are adding Pricing Offsets to a parent listing for the first time and do not select **Include Offsets**, a reminder will appear letting you know the offset will not be copied to child listings.

## **Troubleshooting Common Errors**

### Issue: **No Child Listings Found**" /** other listings are not showing on the dropdown
**
****![image](https://help.pricelabs.co/galleryDocuments/edbsn1c1fa8137c8075d441411f5fd739321998660cb2201d7effd6fff56b1954093658fde268031f8c3f5415a172ed913468?inline=true)****
1. **Cause:** The location of the child listing does not match the location of the parent listing.
2. **Solution:** Kindly ensure that the location coordinates indicated for each listings are the same. You can follow our guide on [updating listing location](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs#What_happens_if_your_listing_location_is_incorrect)

## **Video
**

**
****
****
**
