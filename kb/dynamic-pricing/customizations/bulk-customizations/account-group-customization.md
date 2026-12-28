---
title: "Managing Multiple Listings with Account and Group-Level Customization"
permalink: "account-group-customization"
article_id: "388498000006733123"
source: "https://help.pricelabs.co/portal/en/kb/articles/account-group-customization"
category: "dynamic-pricing/customizations/bulk-customizations"
updated: "2026-11-24"
created: "2019-09-19"
tags: "bulk pricing, group level, account overrides, account level, date overrides, update groups, bulk edits, grouping, fixed price, group overrides, group customization, overriding, bulk overrid, bulk"
---

# Managing Multiple Listings with Account and Group-Level Customization

Having multiple listings can be tedious to manage one by one. Thus, PriceLabs allows managing customizations and creating date-specific overrides on the Account and Group-Level making managing multiple listings at once quick and easy.

## Before You Start

1. Account, group, and listing level customizations are not all applied at the same time. There is a hierarchy being followed. Learn more about this at [**Understanding Customization and Date-Specific Override Hierarchy**](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy).

2. **Sub Groups** feature needs to be enabled. If you need this feature, please check and enable it in the [Control Panel](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel#Accessing_the_Control_Panel).

# Account-Level Customizations
Account-Level customizations provide you the option to apply the same settings to all of your listings under a PMS, Channel Manager, or Booking Channel connected to your PriceLabs account.

## **Application scenarios:**

1. **Pricing Offsets** for mapped listings (ex. you have Airbnb and VRBO listings and since VRBO have more fees than Airbnb, you'd like to apply a markup of 8% to all of your VRBO listings)

2. Orphan Prices Premium for all listings under the account (ex. you don't want 1-night orphan gaps to be discounted but rather prefer to set a  20% premium and apply it to all of your listings)

## Steps:
To apply account-level customizations, please follow the steps below:
1. Navigate to **Dynamic Pricing **→ **[Customizations](https://pricelabs.co/customization)**

2. Under the **Accounts **tab, select the account you want to manage

3. Click "**Edit**"

4. Set your preferred customizations

5. Once done, click "**Save Changes**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn295d60c9f5af1aeadf71dec32c07773c92b7a6384272190c8b9350458b22b0d282ffd5ac39f3c12ffdfaa52b8b500e08?inline=true)

# Group-Level Customizations

Aside from Account customizations, you can also create groups to manage multiple listings together. These groups can be anything:
1. **City Names:** If you have listings in multiple cities

2. **Listing Type:** You might want to create separate groups for 1/2/3/4+ bedroom listings

3. **Neighborhood:** If your listings are in different parts of the city, and you want to manage them separately

4. **Owner/Legal Restrictions:** Some of your listings might allow for a short 1 night stay, while others might not be allowed to take bookings shorter than a week

## **Application scenarios:**

1. You have 5 listings and 3 of them have 2BR but they are located in different neighborhoods or buildings and you want to apply the same customizations for the listings so you can create a group customization and apply it to your 2BR listings

2. You have 10 listings; 7 listings are your own properties and 3 listings are owned by your sibling who's letting you manage it. You have different preference on the monthly discount. So you can create 2 group customizations with different monthly discounts and apply it to the respective listings.

# Sub Group Customizations

Aside from Group Customizations, you can now create Sub Groups and it would take precedence over your Group customizations.

## **Application scenario:**

1. You have 10 listings; 5 listings are located in Neighborhood A while the other 5 listings are located in Neighborhood B. You first created 2 groups for each neighborhood with corresponding Last Minute Prices customization. In Neighborhood A, you have 3 listings with 2BR, and on Neighborhood B, you have 2 listings with 2BR as well and you'd like them to have the same Minimum Weekend Pricing for the 2BR listings. So you can create another group with your preferred Minimum Weekend Pricing and apply it as a sub group to your 2BR listings.

## Creating Group/Sub Group Customizations

1. Navigate to **Dynamic Pricing **→ **[Customizations](https://pricelabs.co/customization)**

2. Under the **Groups **tab, click "**Create Group**"

3. Select the group you created and click "**Edit**"
4. Set your preferred customizations

5. Once done, click "**Save Changes**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn295d60c9f5af1aeadf71dec32c07773cdc874754111a7dfa93b785a5c32e17090845e53178b210cf6e70fab9833c9db4?inline=true)

# Applying Group/Sub Group Customizations

1. Please note that, by default, you will only see the option to add Group. If you want to add a Sub Groups too, please reach out to  [**support@pricelabs.co**](mailto:support@pricelabs.co).
2. There are 3 ways you can apply group customizations to listings:

  1. From the [**Manage Listings**](https://pricelabs.co/mappings) page:
![image](https://help.pricelabs.co/galleryDocuments/edbsn12c0cd652ec03a7e986083a4ef4cdc21f1dd1e1cbe0b6fd8ecb9bb731b8d1a46370910cc9ed8b151e054ea4f6af678f1?inline=true)

  2. From the [**Review Prices**](https://pricelabs.co/pricing) page: 
![image](https://help.pricelabs.co/galleryDocuments/edbsna0a07b0a94b4f4a2bb253feaea762cde16d964966964e434c3d242bc4f833536becadcbb195541e9b7c8ac6fe6baae43?inline=true)

  3. From the [**Multi Calendar**](https://pricelabs.co/multicalendar) page: 
**Note**: Make sure to enable **Groups **and **Sub Group **under the **Column Visibility** to manage the Group Customizations in the Multi Calendar.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb2e1c57187a780e3db85081d9358b4d8595c76181b4bca4e4b649d16b4e3e7d712940c59cc39108114b359b7d474c957?inline=true)

## Assigning a Group/Sub Group Customization to multiple listings

1. Navigate to** Dynamic Pricing **→ [**Manage Listings**](https://pricelabs.co/mappings) page

2. Tick the checkbox of the listings you want to assign the same group to

3. Click "**Assign Group**" from the toolbar that will appear on the bottom part of the screen

4. Select the corresponding group and sub group then click "**Update**"

### Important Notes:

1. When no Group is assigned to a listing, you won't be able to assign a Sub Group

2. If you assign the same Group Customization as the Sub Group, the system will automatically change the Sub Group to "Nothing Selected" as a listing cannot have the same Group and Sub Group

3. If you assign the same Sub Group as a Group Customization, the system will automatically change the Group Customization to "Nothing Selected" and the Sub Group will automatically be disabled

## Group and Sub Group Occupancy

The "**Group Calendar**" allows you to view the collective occupancy of listings under the same group or sub group customization. Hovering on each date will display a tooltip of the occupancy details.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfd34d14a0e1e5320a03f6ff873d348ce2f5ff410c1832d30dc5de8a80c7ca4729cfca3a6f491e63de42ed098669f1d3d?inline=true)

If a group is used both as a group and sub group customizations, the occupancy percentages displayed on the calendar will be from the listings under the Group Customizations. You can hover on each date instead to view the corresponding sub group occupancy.

# Adding/Removing Customizations Across Multiple Accounts, Groups, or Listings

When updating customizations for multiple groups or accounts, you can edit or remove the above customizations in one flow.

1. Navigate to **Dynamic Pricing **→ **[Customizations](https://pricelabs.co/customization)**

2. Under the **Accounts, Groups, or Listings **tab, tick the Accounts, Groups, or Listings you want to manage. And, click **Edit Customization**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn46a90f299962a855db062eab1d84bfe7d8c50357b2e44f26226dccc33e6ed0607df4d391657c0e81ec76175471fdcbeb?inline=true)

3. Select the Customization you wish to edit.
![image](https://help.pricelabs.co/galleryDocuments/edbsn763b743865dfad3147308bac1c4c8aed552dd7a483567bf9dec8c4f5dfd78cb8b2a4c7d703344bc2086032cef31e2cd3?inline=true)
4. Select if you wish to add or remove the customization.

5. Apply the changes and click **Preview & Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn243fd354e762c65073af6b2acd63c24021614112bb41d7f010000731aca49f0a90ce47f2960de1dfb305765efb87a11d?inline=true)

**Limitations:**

1. Selections that include a mix of old and new algo (HLP) listings can only add or update custom values. Market-driven or PriceLabs-determined options won’t be available for these mixed selections.

# Account/Group Overrides

When you're making overrides at a group or account level, it's generally better to do those in percentages instead of fixed values since different listings might have different base/min/max rates and you don't want the same fixed amount on each of those. Here's a quick explanation of the options available:

## Price Adjustment

1. **% change on recommended price** - This option lets your prices stay dynamic by applying adjustments on top the current recommended price (which comes from applying seasonal, day-of-week, lead-time, holiday/event factors, and customizations on the base price). If the base price is 100, and the other factors (seasonal, day of week, etc.) amount to a 30% increase, then the final price would be 130.

  1. If you now add a 20% override, the price will be 130*1.2 = 156

2. **% change on base price (fixed)** - This is the fixed price option at the account or group-level, where if the base price was 100, and you choose 20% change on base price, you're requesting the new price to be 120 (all other factors applied by PriceLabs are ignored). We don't show this option by default since it can be error prone if you have different types of listings in a group/account that don't all need the same price. If you need it for your use case, please send a request to support@pricelabs.co to enable this to your account.

3. **Fixed** - This lets you enter a fixed value instead of %. This is also only available for the Group Overrides.

## Min Price Adjustment

1. **% change on base price** - This option sets the new min price to be relative to the base price for the listing.

2. **% change on min price** - This option sets the new min price to be relative to the min price for the listing.

3. **Fixed** - This lets you enter a fixed value instead of %. This is also only available for the Group Overrides.

## Max Price Adjustment

1. **% change on base price** - This option sets the new max price to be relative to the base price for the listing.

2. **% change on max price** - This option sets the new max price to be relative to the max price for the listing.

3. **Fixed** - This lets you enter a fixed value instead of %. This is also only available for the Group Overrides.

## Base Price

Just like minimum and maximum price adjustments, you can also specify a different base price for a certain set of dates. Please note that this feature is only available on request. You can send a request to [**support@pricelabs.co**](mailto:support@pricelabs.co)** **to enable this to your account.

For more details on overrides, you can read our main guide [**here**](https://help.pricelabs.co/portal/en/kb/articles/date-specific-overrides).

## Applying Account or Group-Level Overrides

1. Navigate to **Dynamic Pricing **→ ** ****[Customizations](https://pricelabs.co/customization)**.

2. Go to your preferred level.

3. Click "**Account Calendar**" or "**Group Calendar**" across the name of the account or group.
4. Click "**Add**" or go through the calendar then click (and drag) the dates you want to apply an override

5. Set your preferred override settings

6. Once done, click "**Add**"
![image](https://help.pricelabs.co/galleryDocuments/edbsnd3b905ee50d05a81cb577c5fa55dbfbde9c5fadbcdab715c80f812c6c2a0bd8d42d3cdd28e3735f69ea81300c91ca464?inline=true)

### Important Notes:

1. Please be aware that we follow a hierarchy when applying the customizations. In general, for each customization, listing-level settings override account and group-level settings. We highly encourage you read through the full details [here](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy).

2. Fixed Price > % change on Base Price overrides supersedes other customizations with fixed price and listing-level fixed minimum and maximum price overrides.

## Bulk Refresh and Sync
Bulk refresh and Sync make it so much easier to refresh the calendar and immediately sync prices of multiple listings. 
### Account Level Refresh or Sync

1. Click on **Dynamic Pricing** from the top

2. Select **[Customizations](https://pricelabs.co/customization)**
3. Go to **Accounts **tab

4. Click the **3 dots** to the right of the account that you want to refresh or sync. 

5. Select: 

  1. **Sync Now** - The prices of all listings under the account will be synced to your booking channels or PMS. 

  2. **Refresh Listings in account** - Changes made to all listings under the account will reflect on all listings' calendar.  
![image](https://help.pricelabs.co/galleryDocuments/edbsncc999a1c644f57f7faeb8f45b32c3ba9dea236a8a63b7c5bc05408de395cafca44e6337f17bd448ad36ca5664ddbb740?inline=true)

### Group Level Refresh or Sync

1. Click on **Dynamic Pricing** from the top

2. Select **[Customizations](https://pricelabs.co/customization)**
3. Go to **Groups **tab

4. Click the **3 dots** to the right of the group that you want to refresh or sync.

5. Select:

  1. **Sync Now** - The prices of all listings under the group will be synced to your booking channels or PMS.

  2. **Refresh Listings in account** - Changes made to all listings under the group will reflect on your calendar.  
![image](https://help.pricelabs.co/galleryDocuments/edbsn5bdf265916cf4ff1ec3adb4ba21c016311748acd5f4d7a9f10344f1d1aae2b1a7bf19ade90292c632f71eb9ee355479e?inline=true)

## Customizations Table View

To enhance the efficiency of managing and comparing customizations assigned to different levels, you can use the table view from the [**Customizations page**](https://pricelabs.co/customization).
![image](https://help.pricelabs.co/galleryDocuments/edbsncc999a1c644f57f7faeb8f45b32c3ba9acb02afb6634f298f5106ade56f6797bf89e8a3bf0e92dd310cd38a19f8cc9a6?inline=true)
For more information, you can check: [**Table View for Customizations**](https://help.pricelabs.co/portal/en/kb/articles/table-view-for-customizations#What_is_Table_View)
## Adding Notes

You can also add notes on the group and account level by clicking on the highlighted icon below.
![image](https://help.pricelabs.co/galleryDocuments/edbsna20af3b70287f6d17eb4cab12c1c6eb7b42b4ca161899f41a8f844afa18f4b3d05542a4a5d6464365e57afc6b90f7954?inline=true)

You can click on "All Notes" to check the notes added for that particular group/account. You can also set a reminder or pin important notes. Please feel free to check:** **[**Notes**](https://help.pricelabs.co/portal/en/kb/articles/notes)
## Video
