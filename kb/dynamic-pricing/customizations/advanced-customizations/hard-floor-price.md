---
title: "Hard Floor Price"
permalink: "hard-floor-price"
article_id: "388498000619106187"
source: "https://help.pricelabs.co/portal/en/kb/articles/hard-floor-price"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-11-29"
created: "2026-11-29"
---

# Hard Floor Price

The Hard Floor Price is a pricing customization in PriceLabs that sets a price floor your final price will never go below. It works as a final check, so no customization, rule, or override can take a price under the amount you set.

## Why This Matters

The listing minimum price is not absolute. Fixed price DSOs, last-minute fixed prices, and min price rules such as Last-Minute or Orphan Minimum can all push the final price below it. The Hard Floor Price closes that gap by guaranteeing a lowest price for every night.

## How It Works

The Hard Floor Price is applied as a customization, just like the Minimum Price. After every customization, rule, and DSO has been applied, any price that falls below the floor is raised to it. Prices already above the floor are not changed.

## Before You Start

1. This feature may not be enabled by default for your account. If these options are not visible in your account, please check and enable it in the [Control Panel](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel#Accessing_the_Control_Panel).

## Setting the Hard Floor Price

To set the Hard Floor Price for a listing:

1. Head over to your **P**[**ricing Dashboard**](https://app.pricelabs.co/pricing) → **Review Prices** on the listing.
2. Once on the **Pricing Calendar**, click the "**Edit**" button on the **Customizations** panel.
3. Under All Customization, select **Hard Floor Price**.
4. Select **Same as listing minimum** or **Custom**. If you choose Custom, enter your floor value.
5. Click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn214686000218005d7b2685dd1f92ce704fd4a7d9bdc2337b263654efe8ab1fa4844dccf3a4a8158cb456170cfedbd875?inline=true)

## Options by Level

The options you can choose depend on the level where you set the Hard Floor Price:

- Account, Group, and Sub Group:
  - **Same as listing minimum:** The floor follows each listing's minimum price and updates automatically whenever that minimum changes.

- Listing:
  - **Same as listing minimum:** The floor follows the listing's minimum price.
  - **Custom:** You enter your own floor value. This is usually lower than the listing minimum.
