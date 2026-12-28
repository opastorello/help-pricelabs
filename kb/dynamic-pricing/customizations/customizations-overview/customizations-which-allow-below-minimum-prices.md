---
title: "Customizations which allow Below Minimum Prices"
permalink: "customizations-which-allow-below-minimum-prices"
article_id: "388498000077899409"
source: "https://help.pricelabs.co/portal/en/kb/articles/customizations-which-allow-below-minimum-prices"
category: "dynamic-pricing/customizations/customizations-overview"
updated: "2026-05-26"
created: "2022-07-05"
tags: "below minimum, lower than minimum, minimum price"
---

# Customizations which allow Below Minimum Prices

As explained [in this article](https://help.pricelabs.co/portal/en/kb/articles/what-are-minimum-base-and-maximum-prices-how-to-set-them-up#Minimum_Price), **"the minimum rate is the lowest price a user sets for their listing"**—meaning it is the **minimum** recommended rate from PriceLabs for that listing, no matter what other customizations are applied.

However, there are certain **customizations that act as exceptions** to this rule. In these cases, the effect of the **Minimum Price is canceled or overridden**, allowing the final price to go below the set threshold.

Below, we’ll go over the different **customizations that can override the Minimum Price** and how they function.
# **Customizations That Can Override Minimum Price**

## **Date-Specific Overrides (DSO)**

- PriceLabs allows you to create **[Date-Specific Overrides (DSO)](https://help.pricelabs.co/portal/en/kb/articles/date-specific-overrides)** to set custom prices for specific dates or date ranges.

- **Only a Fixed DSO** can override the Minimum Price since you are entering a manually set price.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd01231e0f5f08134c33fba34169dad1592a1200b875a1d1a3c5fb28d8a83fcce0a7fed6de24e86af249828e86bc54f17?inline=true)

- When applying a Fixed DSO, other pricing adjustments will **no longer apply** to that date.

- If you attempt to set a Fixed DSO below the Minimum Price, you will see a warning message. Simply click **"Update"** to proceed.
![image](https://help.pricelabs.co/galleryDocuments/edbsn857dc525a8a5a15a0cd6da82eb21fdbfe552f2d2bd714be092b6241122f77661dd752b69dfc8b039eba235ff9c4dc959?inline=true)

- **Example:
**
  - If a listing has a **Minimum Price of $2,000**, but a **Fixed DSO of $1,800** is set for a specific date, the override takes effect, and the price will drop to **$1,800** instead of maintaining the minimum rate.
![image](https://help.pricelabs.co/galleryDocuments/edbsnac037757a03a0180896f1cf14e2cbf8607c93d7b0e1d1d1624d628cdeaff675f081c32c95813d75893becccdeb562995?inline=true)

## **Custom Seasonal Profiles**

- [**Custom Seasonal Profiles**](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings) allows you to define **seasonal Minimum, Base, and Maximum Prices** for specific time periods throughout the year.

- If a **Custom Seasonal Profile is active**, it **overrides the standard Minimum, Base, and Maximum Prices** for that duration.

- **Example:
**
  - If you create a **Custom Seasonal Profile** that sets a **Minimum Price of $1,100 from October 1 to October 31**, then **$1,100** will be the enforced minimum for that entire period—**not the listing’s default Minimum Price**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnbd4e22574f3d85b2fe8e9256729d0c2d1efbb787df4518a0fbe5f69c185d3d5ad646aea5a38ce94807794426d20adef3?inline=true)

- **Note:
**
  - If the **Base and Maximum Prices** are left blank in a Custom Seasonal Profile, PriceLabs will continue using the listing’s standard rates.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd4a3babca078ee443659aed79efb64dcfd92bdeb3456ef0f45c7297ca1e9ae1fa2fed7fb84127b901eb9d2844fdf2928?inline=true)

## **Fixed Last-Minute Prices**

- **Only [Fixed Last-Minute Prices](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices#Available_Options_Listing_Level:~:text=Fixed%3A%20Sets%20a,day%2010.) can override the Minimum Price.
![image](https://help.pricelabs.co/galleryDocuments/edbsn785ab5242470a60bfb32c5ac7015544f64dd133bd9e64c6cd0ffe5bf02f85d4150f95c58a590d5572cb2ed334fd26b6a?inline=true)
**
- If you apply a **% Flat or % Gradual Last-Minute Discount**, it will still respect the Minimum Price.

- **Example:
**
  - If a listing’s **Minimum Price is $1,100**, but you set a **Fixed Last-Minute Price of $800**, the system will **use $800 as the final price** instead of the minimum threshold.
![image](https://help.pricelabs.co/galleryDocuments/edbsn49bf8aeed95e1ee112355ab9b5ca19771ed11bc7cbc4eb03830aedb54e99617fba1a1b4dfe42d879a04dd77b54341f86?inline=true)

## **Pricing Offsets**

- The **[Pricing Offset](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings)** customization allows you to set a **Fixed or Percentage-based discount/premium** on top of your listing’s recommended price.

- Since this customization directly **modifies the final price**, it can **reduce the listing price below the Minimum Price**.

- **Example:
**
  - If a listing’s **Minimum Price is $2600**, but a **Pricing Offset lowers it to $2,340**, the system will apply the adjusted lower price.
![image](https://help.pricelabs.co/galleryDocuments/edbsnbd4e22574f3d85b2fe8e9256729d0c2dec32a94c8284c8e705a8876474cfaa9a93f3e53f4740e64439a7cb29ed8d022a?inline=true)

## **Weekly & Monthly Discounts**

- [**Weekly and Monthly Discounts**](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount) are designed to encourage **longer stays** by providing a price reduction for bookings of a **full week (7+ days) or a full month (30+ days)**.

- These discounts are applied **after** PriceLabs' pricing recommendations are sent to the connected platform.

- **Example:
**
  - If a host applies a **20% Monthly Discount**, PriceLabs will continue sending daily rates as usual. However, if a guest books for **30 days or more**, the system will apply a **20% discount** to the total booking cost.

- **Warning:
**
  - Because Weekly and Monthly Discounts are applied **on top of** PriceLabs' recommended rates, the **average daily rate for long-term stays may drop below the set Minimum Price**.
