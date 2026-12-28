---
title: "Migrating to Hyper Local Pulse (more than 10 listings)"
permalink: "migrating-to-hyper-local-more-than-10-listings"
article_id: "388498000157055112"
source: "https://help.pricelabs.co/portal/en/kb/articles/migrating-to-hyper-local-more-than-10-listings"
category: "dynamic-pricing/algorithm"
updated: "2025-04-12"
created: "2023-09-22"
tags: "bulk migration, hyper local pulse, bulk migrate, large account, v2, algorithm, new algorithm"
---

# Migrating to Hyper Local Pulse (more than 10 listings)

The Hyper Local Pulse (HLP) algorithm is our most advanced pricing model, designed to help you get the most out of local demand trends. If you’re managing many listings or using groups in PriceLabs, this guide will help you migrate efficiently.

## Before You Start

- If you’re new to PriceLabs, your listings are **already using HLP** — no action needed!

- For any questions, reach out to [support@pricelabs.co]().

## Step 1: Create or Identify Listing Groups

If you manage many listings, we recommend organizing them into **Groups** for easier migration. If you’re not using Groups, consider how you categorize your listings — by **City**, **Region**, or **Property Type**.

### Best Practice

1. Pick 2-3 listings from each group to review and migrate first. Once you’re confident, you can migrate the entire group.

2. To filter listings by group:
  1. Go to your [**Pricing Dashboard**](https://pricelabs.co/pricing)
  2. Click **Filter Listings**

  3. Filter by Group, City, or any custom label
![image](https://help.pricelabs.co/galleryDocuments/edbsnfefce656fc7e28d0734494ab9c452c3cd7432f96f7f7e3982f79e4bc41362ff33a2443385c9c8776319606643ce89a10?inline=true)

## Step 2: Migrate 2-3 Sample Listings

You’ll start by migrating a few listings first, to review pricing and customizations.

**Watch: **[**How to Migrate to HLP in 5 Simple Steps**](https://youtu.be/RlrjpDKsMfU?feature=shared)

### Step 2.1: Enable the Algorithm Version Column

1. Go to the **[**Pricing Dashboard**](https://pricelabs.co/pricing)**
2. Click **Row/Column Visibility
**
3. Tick the checkbox for **Algorithm Version
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcJPyOg5dEpX1hFASN6AYlDzwseYdDQHuCJmqy5onGTJNzp0EwUWFvvzXPhVM_KW5i6VYTPSV90xn_hkiDXugLuq134QxOXjj8O2DIpKSIGc169HMHyit0r7uNiph5zaaIV8N2N?key=AILkEF81mHQDzr6JfWxvOjEB)**

You’ll now see which listings are using the old algorithm and which are on HLP. Listings on the old algorithm will show a **Start HLP Migration** button.

**Note**:
1. If you have child listings, they will be migrated with the parent by default.

2. If you manage customizations separately for child listings, uncheck the "Migrate Child Listings to HLP" checkbox.

3. The Algorithm Version column updates only after a Save & Refresh, especially if you changed Group or Account-level customizations.

### Step 2.2: Open the Migration Screen

1. Click the **Start HLP Migration** button
![image](https://help.pricelabs.co/galleryDocuments/edbsnfece6cc7da7517f7dcc1570af1e9698777c945fba5e16f25f29d4836562c76a6252bb0e3249fae5d54eaeca819249f73?inline=true)

2. Toggle **Switch to New Algorithm
**
3. Select **New Algorithm (Hyper Local Pulse)
![image](https://help.pricelabs.co/galleryDocuments/edbsn7a69f93367c94c82fdb8e51e605577f80ab7fac024667d9cc7ddeef761c9f884d1f43a17a5e2bd8ae768f09c646a6535?inline=true)

**

You’ll now see:

- A **recommended base price
![image](https://help.pricelabs.co/galleryDocuments/edbsnc9e29e83d6c281a0927e5dd4135cbd0b7b98372ef1b3ef43522ca1c6171383b760ce5fac0990022bacdf275b7da5e7d2?inline=true)
**
- A **personalized chart** comparing your current and future prices
![image](https://help.pricelabs.co/galleryDocuments/edbsn2df768ca708e519f0db6f737aa5b0738a50971d054667cee52e56f2b924820124a8d393dc1c7facc1b8483697323501e?inline=true)

- Customization suggestions tailored to your listing
![image](https://help.pricelabs.co/galleryDocuments/edbsnff8615ee5e9a7f8c57aa386c83d9c431baed12d2ddf07a69c559467ddc198f09698933e1a3a81da20cf309942639016d?inline=true)
  - **Note**: The screen is personalized — you'll only see relevant suggestions. You can hover over the yellow boxes for more info.

>

### Step 2.3: Review and Adjust Base Price

If there’s a significant difference in pricing due to the algorithm switch, we’ll recommend a new **Base Price**.

- If you want to use it, click **Accept Base Price & Save Changes
**
- If not, check **Don't save base price change**, then hit **Save Changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn2df768ca708e519f0db6f737aa5b073878579075f56607b805845148d6430eec2fd2cd5fcda7101888a0d0a5023afa77?inline=true)
**

### Step 2.4: Review and Adjust Customizations

You'll see suggestions for updating your customizations during migration. Here's what to look for:

1. **Demand Factor Sensitivity**
With HLP, the event and holiday pricing is improved, and we believe you don't need to make adjustment to this setting further. Hence we suggest you to switch it to "Recommended" option. Below image shows how the setting suggestions/tip looks like at listing and group/account level:
![image](https://t3381668.p.clickup-attachments.com/t3381668/75255a17-12ee-4f7e-b6d3-e8fa4a063429/image.png)
2. **Day of week pricing adjustment**
With Hyper Local Pulse, we believe you wouldn’t need to adjust your day of week pricing adjustments, as the algorithm should do it better. Hence we suggest you to change the values to 0 in all the fields. Below image shows how the setting suggestions/tip looks like at listing and group/account level:
![image](https://help.pricelabs.co/galleryDocuments/edbsn83bf652df0dbd8cc0d23c182e523fd26ac3cd8959d36b27bf8c966a928081f06d50bb112ec2000fca08f2ee54c84ab8c?inline=true)
3. **Custom Seasonal Profile (Seasonal Base Prices)
**With Hyper Local Pulse, we believe you don’t need to adjust your base price with season as the algorithm should be doing a better job at the same. Hence, we suggest you to remove “Base Price” field in your seasonal profiles. We recommend to keep Min Price and Max Price. Below image shows how the setting looks like at listing and group/account level:
![image](https://help.pricelabs.co/galleryDocuments/edbsndef6f2fe7a5e01a437debfead4746d9ec33d30670a06632fad0dec4ddb7ab34295bd2454f503aeb023d77c113860b3a5?inline=true)
4. **Seasonality**
With HLP, the seasonality calculation is improved, and we believe you don't need to make adjustment to this setting further. Hence we suggest you to switch it to "Recommended" option. Below image shows how the setting suggestions/tip looks like at listing and group/account level:
![image](https://help.pricelabs.co/galleryDocuments/edbsn9eb5667568c5d0c2e87e0adcd2395817192667ff1cba862f817e83fc519b77a6885f5d685e17e97b00ed6dd01b1f88d1?inline=true)
**Important**: Ensure you’re using PriceLabs **Seasonality **and that the setting is on **Recommended **to get the most benefit from HLP.

### Step 2.5: Preview the Chart & Save Changes

![image](https://help.pricelabs.co/galleryDocuments/edbsn4b3f8283f398c75888740c4f2174406f52dae99e29268e1423463b37b245362867b682acd88523762080b6366af00bec?inline=true)
**The migration screen shows a chart with three lines:**

- **Present Prices – Saved Customization**: Your current settings with the old algorithm.

- **Final Price – New Algo (Unsaved Customization)**: Prices based on HLP + any adjustments you’ve made.

- **Price with Default Customizations – New Algo**: Prices from HLP using only default settings (e.g., last-minute, orphan day, occupancy-based).

**Use this chart to:**

- Compare old vs. new prices

- See how weekends, holidays, and seasonal trends are priced

- Zoom in on specific dates for a closer view

- Don’t forget to click **Refresh Graph** after each change to preview how your prices will update.

**Once you’re happy with everything:**

- Click **Accept Base Price & Save Changes
**
- Or check **Don't save base price change** and click **Save Changes**

**Congrats!** You’ve successfully moved your listing to Hyper Local Pulse!

**Repeat steps ******2.1 to 2.5****** for other listings in the group.**

1. **Note**: The checkbox to migrate child listings with the parent is enabled by default. If you manage child listings separately, uncheck this option.

## Step 3: Migrate the Entire Group to HLP

**Once you’ve reviewed and migrated a few listings, you can migrate an entire Group or Account**.

1. Navigate to **Dynamic Pricing > [Customizations](https://pricelabs.co/customization)**
2. Go to either the **Account **or **Group **tab

3. Select the **Account **or that you wish to migrate

4. Click "Review Migration"
![image](https://help.pricelabs.co/galleryDocuments/edbsn74f28acf4ebec9d9e5c3c38d09d4af0889a7af01eb8f563545ec4797cc8d825f34de2ff6d2e11f722bec3debae199211?inline=true)

**In the migration window:**

- Toggle Switch to New Algorithm

- Choose New Algorithm (Hyper Local Pulse) from the dropdown
![image](https://help.pricelabs.co/galleryDocuments/edbsnd1dbc5294dbc69e2749d129d082f230744f5adbc9cbbd8ff26d268e57c2d988f491557c8c5125c90e35437da0f74c913?inline=true)
- Update customizations based on suggestions (hover over yellow boxes for tips)
![image](https://help.pricelabs.co/galleryDocuments/edbsn664b243be52ed6d53f8effbdc165d01166520f6779c5cd437ea45df24a07fcf6d4124f186ff920acf3ce4ac8bcfea4ba?inline=true)
  - Warning: If you have these customizations set at the listing level, they must be updated:

    - Demand Factor Sensitivity: Set to Recommended

    - Day of Week Pricing Adjustment: Set all values to 0

    - Seasonality: Set to Recommended

    - Seasonal Base P**rice**: Remove the **Base Price** fiel

- Click **Save Changes** to start the migration.

- For accounts with ~10 listings, this may take around **10 minutes**.

- After migration:, visit **Base Price Help** for each listing to review updated recommendations.

## Reviewing Price Changes

To preview pricing impacts for a listing:

1. Go to the **Migration screen
**
2. Adjust customizations

3. Click **Refresh Graph** to preview before saving

This lets you compare HLP vs. the old algorithm and make informed decisions before migrating more listings.
