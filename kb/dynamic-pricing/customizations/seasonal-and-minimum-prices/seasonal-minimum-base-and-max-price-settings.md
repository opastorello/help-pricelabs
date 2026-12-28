---
title: "Seasonal Pricing Settings"
permalink: "seasonal-minimum-base-and-max-price-settings"
article_id: "388498000006733213"
source: "https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings"
category: "dynamic-pricing/customizations/seasonal-and-minimum-prices"
updated: "2026-12-03"
created: "2019-12-19"
tags: "seasonal profile, custom seasons, seasonal prices, seasonality, custom profile"
---

# Seasonal Pricing Settings

PriceLabs' default pricing setup already accounts for seasonality based on market data. You can also set seasonal price and minimum price settings using date-level overrides. However, Custom Seasonal Profiles offer an additional layer of flexibility, making them useful if you:

- Operate in a highly seasonal market and manage high-end properties where market seasonality alone may not be sufficient.
- Manage properties with limited flexibility in pricing.
-
Have luxury properties with a very small competitive set.

-
Want more control over your pricing while still leveraging PriceLabs' automation.

## **Before You Start
**

1. **PriceLabs' algorithm already factors in seasonality, so setting a seasonal base price may cause for both the default seasonality factor and the seasonal base price to be applied, leading to incorrect rates (too high or too low). Proceed with caution**. Click here to learn more about **[Seasonality Factor](https://help.pricelabs.co/portal/en/kb/articles/seasonality)**.

2. Hierarchy: Please note that when seasonal profiles are set, values set in the seasonal profile applies instead of the default set in the listing, group, or account. For more information, please see: [Additional Notes](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings#Interactions_with_Date_Specific_Override)

3. These settings can be accessed at the Listing. You can also apply it on the Group or Account level in the [Customizations Page](https://pricelabs.co/customization).

  1. The ‘fixed’ price type is not available at the Account level; it must be set at either the Listing or Group level.

4. If these options are not visible in your account, please check and enable it in the [Control Panel](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel#Accessing_the_Control_Panel).

## **How to Create and Apply a Custom Seasonal Profile**

1. From the **Pricing Dashboard**, click **Review Prices** and then select **Edit** in the **Customizations** panel.
2. Navigate to the **All Customizations** tab and click **Custom Seasonal Profile**.
3. Enable the **Custom Seasonal Profile **toggle and click **Edit Profile**.
4.
Choose between **Fixed** or **Percentage** mode.

5. Click **+Add Season Profile**.

6. Enter your season settings:
  -
**Season Name** – Assign a unique name to your season.

  -
**Start and End Date** – Define your season (must be within January to December). If spanning across years, create separate seasons (e.g., one for November–December and another for January–February).

  -
**Min and Max Price** – If left blank, listing-level default prices apply. If set, these override listing-level prices. For percentage-based changes, use a negative sign (-) for reductions.

  -
**Base Price** – To set a seasonal base price. This is not available by default. If you wish to enable this option, click the three dot icon on the right and tick the **"Add Base Price"** checkbox.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0ed247194909c6373ce5523e5db6505bf3e1b20ec3611f7b65b6f6e92be9f7b4626de1f47aa12b904a7c51724455452e?inline=true)

  - **[Min Stay Profile](https://help.pricelabs.co/portal/en/kb/articles/creating-and-using-min-stay-profiles)** – Assign different minimum stay settings for each season.

  -
**[Pricing Profile](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations-profiles)** – Apply additional pricing customizations to each season. This is not available by default. Please reach out to [support@pricelabs.co](mailto:support@pricelabs.co) to request to enable this for your account if needed.

7.
Click **Finish Profile** and then **Save Changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsne3439544290fbb531ccb6dbac3dca7faf7c839e8677636456cd1f93f8dfc196987d54d62ed027b49876f2f83591e52f3?inline=true)

## Deciding between modes: Fixed or Percentage?

1. Setting fixed values on the Custom Seasonal Profile allows you to directly configure seasonal min, max and base prices - this is recommended when using this setting on a listing level.

2. On the other hand, when used on a group level, it can be more convenient to set up seasons as a percentage, since listings in a group can have different min, max and base prices. In this case, the percentage value configured in the profile is applied as a "% change" to the listing-level values.

3. For example, a percentage value seasonal base price of 20, for a listing that has a base price of $100, will result in a Seasonal Base Price of $100 * 1.2 = $120.

## Repeating Seasons vs Non-repeating Seasons

1. By default, seasonal profiles are set to apply to the same season each year. For example, if you create a profile for your peak season, it will automatically be applied in future years. This is known as Repeating Seasons. 

2. In contrast, Non-repeating Seasons apply only to a specific year, allowing you to set up seasonal profiles for particular times within a single year without affecting other years. You can also set up different Non-repeating Seasons per year.
![image](https://help.pricelabs.co/galleryDocuments/edbsne3439544290fbb531ccb6dbac3dca7fafb6e36fb1a507cc460160c0526d1a8bcaeadd84c219b13d9a51bc9e3adb88029?inline=true)

3. Please note that Non-repeating profiles are available only by request. To set up Non-repeating profiles, please reach out to us at [support@pricelabs.co](mailto:support@pricelabs.co).

4. Repeating Seasons vs Non-repeating Seasons can both be applied together. However, non-repeating seasons will take preference.

## **Can a Listing Have Seasonal Profiles on Different Levels of Customization?**

No. As with other PriceLabs' customizations, if a Seasonal Base Profile is active at the group or account level, and the listing level, only the listing applies (you can read more about our customization hierarchy [**here**](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy)). This also means that percentage values set up on a group level are not applied to seasonal values set up on a listing level, percentage values are always applied as a percentage of default min, max and base prices configured on a listing level. 

### Important Notes:

1. As mentioned above, if a season's min/base/max price are left empty, the listing level min/base/max price will get used.

2. Once you've set seasonal min/base/max prices, the listing's usual min/base/max prices will be ignored whenever the seasonal price is filled in.

## **Deleting a Base Price from a Custom Seasonal Profile**

1. From the **Pricing Dashboard**, click **Review Prices** and then select **Edit** in the **Customizations** panel.
2. Navigate to the **All Customizations** tab and click **Custom Seasonal Profile**.
3. Click **Edit Profile**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2b0eebe119bc70d41564345c042356966fb4004ee6d9b5be8079677b89612162512d6c0732c3890bee0f3e057f6e5e68?inline=true)

4. Delete the values in all **Base Price** fields.
5. Click **Finish Profile**.
![image](https://help.pricelabs.co/galleryDocuments/edbsndd32ae77f5a8418f7d096686de3b418b9dc707cd3ceedea78cfeb5e44ef5dd6161f018bc753b4ffcd22c20e13db692a9?inline=true)

6. Head to the **Seasonality Factor Sensitivity **setting and set it to **Recommended** and click **Save Changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn281d0f38a6126dec17aaeda8297bb050764d4f0aca1d4631ed013094da4543f12396457790a023f8bf19dba6775a954c?inline=true)

## **Additional Notes**

### **Interactions with Date Specific Override
**
When you set up seasonal min/base/max prices, this serves as your base price for the season and so Date Specific Overrides are applied on top of it. This means that:

1. If Date Specific Override is fixed, that is applied regardless of the seasonal min/base/max prices.
2. If Date Specific Override is % change, DSO is applied over the seasonal min/base/max prices.
3. For example, if you have 20% on min price in the Custom Seasonal Profile and another 10% change on min price in Date Specific Override, then 20% is applied first then 10% is added on top.

### **Important Considerations
**

- Once seasonal min/base/max prices are set, the usual listing-level min/base/max prices will be ignored for the specified season.
- However, if min/base/max prices in a season are left blank, the default listing-level values will apply.

- Seasonal profiles are applied annually (January–December) and will be used for the current and future years.

- You can download a **CSV file** of your seasonal profiles for mass edits or replication across multiple listings.

## Video
