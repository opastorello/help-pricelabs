---
title: "How to Integrate PriceLabs with RoomRaccoon"
permalink: "how-to-integrate-pricelabs-with-roomraccoon"
article_id: "388498000363145922"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomraccoon"
category: "dynamic-pricing/integration/n-s"
updated: "2026-08-14"
created: "2025-07-31"
tags: "raccoon, roomraccoon, room raccoon"
---

# How to Integrate PriceLabs with RoomRaccoon

PriceLabs can send **daily rates and minimum stay requirements** for up to **365 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/13TuzGIbIxiLEEOvJfiISt4n6kVZCFhgCbPtDaalpr4k/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

1. Kindly request your Hotel ID from RoomRaccoon before connecting PriceLabs.

2. You'll also need to ask RoomRaccoon team to enable the rate plans you want to import to PriceLabs for the different room types.

3. If the location of your listing is wrong in PriceLabs, you can update it following: [**How to Edit Listing Location in PriceLabs?**](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs)

## Step 1: Request the Connectivity from RoomRaccoon 

1. Go to the Marketplace 
2. Select RMS 
3. Click on the + sign to request the connectivity 
![image](https://help.pricelabs.co/galleryDocuments/edbsn7b2e186872c96f7fee245ded713ee7e70cfa643a866abb60d587e413b5817929c96825e5aa1e5539242fff35f8d19069?inline=true)

## Step 2: Connecting RoomRaccoon to PriceLabs

1. Log in to PriceLabs.

2. Click **+ Add/Reconnect Listings**.

3. Select **RoomRaccoon** from the drop-down list and enter your **Hotel ID.**

4. Click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf40f5c0b4e6358c870dabed6262ef4cc07877fd0776238dcc745dbba6eb005a21103fe2a58234ef4a830b077aa7fea70?inline=true)
5. After this step, you should see each room type of your hotel being imported in PriceLabs as individual listings. In order to connect the rate plans, please follow the next steps.

## Step 3: Adding RoomRaccoon Rate Plans in PriceLabs

1. Log in to RoomRaccoon and navigate to Room Types & Rate Plans.

2. Hover over the rate plan you want to add to PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn092607254520d893993702eed6e4900c5d46f7fd05b1358fbf528913cd1e789603239f09e005db0a57f0789010263e35?inline=true)

  1. Copy the Rate Plan ID shown on hover

  2. Note the corresponding Rate Plan Name

**IMPORTANT**: Do not add any derived rate plans. The derived rate plans already inherit their rates in the PMS and syncing from PriceLabs is not needed.

3. In PriceLabs, go to the listing’s Rate Plan Customization screen and click Add New Rate Plan.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd129df72ee61fb830ea1c1f8f9fde2718d690fe783608227fb0c141c4d98afc334c50488c141ffc12cb153eedcf25828?inline=true)

4. Enter the RoomRaccoon Rate Plan Name
![image](https://help.pricelabs.co/galleryDocuments/edbsn35eef29d9d3a1ef2055eac0509d97c9c037fd6b87dee5de96fc2fe01f60d5597ac3e560e3770d9cb5e2c41832d77c5b6?inline=true)

  1. Enter Rate Plan ID with 'RR' as the prefix(example: if Rate Plan ID is 234432 then enter RR234432), then click Add Rate Plan and Save Rate Plans.

  2. Existing rate plans can also be edited using the Edit option shown against each rate plan.
![image](https://help.pricelabs.co/galleryDocuments/edbsn35eef29d9d3a1ef2055eac0509d97c9c8fd7868013b1ba1a79e7e23dff4e4ee2eb6354d23d49dc4e6f844cd7734e20d7?inline=true)

5. Once all required rate plans are added, request the RoomRaccoon team to trigger a sync for those rate plans.

  1. RR will push rates and availability for all configured rate plans to PriceLabs.

6. After the sync, users can review and manage prices for all rate plans directly in PriceLabs

## Step 4: Mapping rate plans in RoomRaccoon

1. Kindly reach out to RoomRaccoon in order to map required rate plans with PriceLabs.

2. RoomRaccoon team will map the requested rate plans for your room types with PriceLabs.

3. Once you receive a confirmation on mapping completion, you may proceed to review prices for your listings in PriceLabs.

4. Note that this step is mandatory and a one time set up for every newly added room type.

## Step 5: Reviewing & Syncing Prices

1. Follow the [**Getting Started**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide) guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**S****ync Now**" to push updates immediately.
4. Check your RoomRaccoon account to verify updates.

## Rate Plan Offset Adjustments

PriceLabs can update all base rate plans in RoomRaccoon for a given property. A **default rate plan** is required for your RoomRaccoon property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default.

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
✅ Join our [**Intro to PriceLabs Live Training**](https://hello.pricelabs.co/training/) for further insights.✅ With these steps, your PriceLabs-RoomRaccoon integration should run smoothly!
