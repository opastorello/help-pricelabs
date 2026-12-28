---
title: "Seasonal Pricing Customizations (aka Pricing Profiles)"
permalink: "pricing-customizations-profiles"
article_id: "388498000168662148"
source: "https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations-profiles"
category: "dynamic-pricing/customizations/seasonal-and-minimum-prices"
updated: "2026-11-29"
created: "2023-11-13"
tags: "pricing profile, pricing customizations, seasonal pricing"
---

# Seasonal Pricing Customizations (aka Pricing Profiles)

## What are Pricing Profiles and how can they help you?

"Pricing Profile" is a feature that we have introduced to solve for specific use-cases for seasonal markets. A "Pricing Profile" is a user-defined set of configuration of Pricing Customizations. You can create this configuration out of the 17 pricing customizations (mentioned below) that PriceLabs provide.

## Before You Start

1. This feature is only recommended for experienced/advanced users, and for Revenue Managers who has a very specific strategy in mind to implement.

2. Please note that Fixed Last Minute and Orphan Day Prices are not available for Pricing Profiles as they can be applied to multiple listings at a time.
3. If you do not see this in your account, you can enable this feature through the **[Control Panel](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel)**

## Customizations under the Pricing Profiles

1. [Last Minute Prices
](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices)
2. [Minimum Last Minute Prices](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices#Minimum_Last_Minute_Prices)
3. [Occupancy Based Adjustments](https://help.pricelabs.co/portal/en/kb/articles/occupancy-based-adjustments)
4. [Safety Minimum Price](https://help.pricelabs.co/portal/en/kb/articles/safety-minimum-price-15-10-2024)
5. [Orphan Day Prices](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations#Orphan_Day_Prices)

6. [Day of Week Pricing](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations#Day_of_Week_Pricing_Adjustments)

7. [Portfolio Occupancy Based Adjustments](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments)
8. [Demand Factor Sensitivity](https://help.pricelabs.co/portal/en/kb/articles/demand-factor-sensitivity)

9. [Far Out Prices
](https://help.pricelabs.co/portal/en/kb/articles/far-out-prices)
10. [Minimum Far Out Prices](https://help.pricelabs.co/portal/en/kb/articles/far-out-prices#Minimum_Far_Out_Prices)
11. [Seasonality
](https://help.pricelabs.co/portal/en/kb/articles/seasonality)
12. [Pricing Offset
](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings)
13. [Length of Stay Pricing](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing) (Only Available for Stays PMS)
14. [Smoothing
](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing#Smoothing)
15. [Extra Person Fee](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee) (This only appears when at least one connected PMS supports the Extra Person Fee)

16. [Weekend Days](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations#Weekend_Days)

17. [Minimum Weekend Prices](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations#Minimum_Weekend_Prices)

### Example

 "No Last Minute Discount" and "No Orphan Day Discount" is a valid configuration. Lets call this profile as "profile A"

For every season in [seasonal profiles](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings), you can assign it a Pricing Profile. Now lets say the "high season" is defined from July 1 to August 1 every year. Now, I can assign "profile A" to "high season" and this is equivalent to saying that for my high season, please don't add any last minute and orphan day discount. The reason could be because my high season I am likely to get booked, so I don't need to discount my prices to get a booking.
From the example above - you see how you can use certain pricing customizations to apply for certain seasons via Pricing Profiles. Also note that this is generally helpful in very seasonal markets, and thus not available for everyone to use. In majority of the cases, PriceLabs algorithm takes care of your seasonal price fluctuations.

### Notes

1. In case you are using Pricing Profiles, and a season doesn't have a profile, we'll use the default selections for the pricing customizations.

2. The above point also implies that any seasonal customization (as defined in your pricing profile), will supersede any listing level customization. Learn more about [customization hierarchy here](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy).

## How to create a Pricing Profile?

### From the Customizations Page

1. Navigate to **Dynamic Pricing > **[**Customizations**](https://pricelabs.co/customization)

2. Go to the **Profiles **tab and select "**Pricing Profile**"

3. Click "**Create Profile**"

4. Set your preferred customizations

5. Once done, click "**Save Profile**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn094e6bfd20d956a3f872340f27b9d072a4a03128672e13f52055379f6f0684b278f7fcacf88e9448ed85ca6eb12efd63?inline=true)

### From the Custom Seasonal Profiles

1. From the **Review Prices**, click "**Edit**" on the **Customizations** panel
2. Under **All Customizations**, click **Custom Seasonal Profile,** enable the toggle for Custom Seasonal Profile, and click "**Edit Profile**"

3. Select the value type (Percentage/Fixed) then click the more menu option (3 dots) to enable the option for "**Add Pricing Profile**"

4. Under **Pricing Profiles**, click "**Create Profile**"

5. Set your preferred customizations

6. Once done, click "**Save Profile**" then "**Save Changes**"
![image](https://help.pricelabs.co/galleryDocuments/edbsnc10ec6c3ebec888fc308398bde08ee2b5949450d99c967ab6dc12ad8bb56b61215610d320de7c309009a3395914afcfe?inline=true)

## Applying a Pricing Profile to a Seasonal Profile

To apply Pricing Profiles on the listing level:

1. From the **Review Prices**, click "**Edit**" on the **Customizations** panel
2. Under **All Customizations**, click **Custom Seasonal Profile,** enable the toggle for Custom Seasonal Profile, and click "**Edit Profile**"
3. Select the value type (Percentage/Fixed) then click the more menu option (3 dots) to enable the option for "**Add Pricing Profile**"
4. Under **Pricing Profiles**, select the corresponding profile

5. Set the other details of your seasonal profile

6. Once done, click "**Save Changes**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn1266a0f099bb0759974c003c3f45a53d3ff2cd96df1d49a4ec409fcbd34ff877647f03ccc32f8bcab74ee4dc8e23b6db?inline=true)

To apply Pricing Profiles on the group and account level:
1. Go to your preferred level of customization and click "**Edit**"

2. Navigate to **More Customizations > Seasonal & Minimum Prices**, then enable the toggle for Custom Seasonal Profile and click "**Edit Profile**"

3. Select the value type (Percentage/Fixed) then click the more menu option (3 dots) to enable the option for "**Add Pricing Profile**"
4. Under **Pricing Profiles**, select the corresponding profile

5. Set the other details of your seasonal profile

6. Once done, click "**Save Changes**"
![image](https://help.pricelabs.co/galleryDocuments/edbsnae81e00ece65ab0da7f4a42ea0208a0dcd51d67661bf28852fa91ec650cb5a160765c2c17959c7e992ea6321eb610750?inline=true)

## Archiving a Pricing Profile
While deleting Pricing Profiles is currently not possible, you can declutter your Pricing Profiles by archiving the ones you no longer use. 

1. Navigate to **Dynamic Pricing > **[**Customizations**](https://pricelabs.co/customization)

2. Go to the **Profiles **tab and select "**Pricing Profile**"

3. Click the **3 dots** beside the "**Edit**" button of a profile, then click "**Archive**"
![image](https://help.pricelabs.co/galleryDocuments/edbsna2c234fcfbe3ee381977e391cceb8ef9d03a324d7c6307d1477366d8455df9c2581a06d109fb5b5c04b560c5ed102c38?inline=true)
To unarchive any archived profiles, follow the steps below:

1. From the **Pricing Profiles** section, click "**Show Archived**"

2. Click the **3 dots** beside the "**Edit**" button of the archived profile, then click "**Unarchive**"
![image](https://help.pricelabs.co/galleryDocuments/edbsnae81e00ece65ab0da7f4a42ea0208a0dc8efefd553ba79ccef21de89fcc337316fb6a1cdf7a28e1de09695a714c21f63?inline=true)
