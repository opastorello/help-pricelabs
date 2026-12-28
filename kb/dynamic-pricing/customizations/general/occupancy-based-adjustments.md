---
title: "Occupancy Based Adjustments"
permalink: "occupancy-based-adjustments"
article_id: "388498000006733095"
source: "https://help.pricelabs.co/portal/en/kb/articles/occupancy-based-adjustments"
category: "dynamic-pricing/customizations/general"
updated: "2026-07-30"
created: "2019-08-08"
tags: "far-out premium, occupancy, occupan, adjustment, matrix, agressive, oba"
---

# Occupancy Based Adjustments

**Occupancy-Based Adjustment** is a customization that enables our system to analyze the **horizontal occupancy** of your listing and make appropriate rate adjustments. This approach considers **both market conditions and your property’s performance** when providing pricing recommendations.

## **Benefits of Occupancy Based Adjustments**

This feature is especially beneficial in the following scenarios:

- **Frequent Base Price Adjustments:
**
  - If you often change your base price based on occupancy trends, this feature can help automate the process. For example, if your listing was performing well but suddenly sees a drop in bookings, the system can adjust rates accordingly.

- **Uneven Bookings Across Similar Listings:
**
  - If you have two similar listings with the same base price, but one is getting booked while the other isn’t (due to factors like reviews or OTA ranking), this tool helps create a more **balanced** distribution of bookings.

- **New Listings Without Bookings:
**
  - If you are launching a new listing and want to offer lower prices for the first few days to attract bookings, this customization allows you to gradually increase the price as bookings come in.

Regardless of your situation, **Occupancy-Based Adjustment** gives you more control over **last-minute** and **far-out pricing** by applying price adjustments based on the occupancy rate of your listing within different time windows.

## **How Does It Work?**

By default, **Occupancy Based Adjustments** allows your listing's price to automatically decrease when your occupancy is low and automatically increase when your occupancy is high, maximizing your revenue. You can check the table below for the adjustments:
![image](https://help.pricelabs.co/galleryDocuments/edbsn519867d70945de5a99ac7d9fdd7d4dc74d5196337a6eae87084134d74de16182fc5e4119ff22546388a9fdb8ff106efc?inline=true)

- This means that:

  - If a listing has **3 booked nights out of 15**, the occupancy rate is **20%** (3/15 * 100%).

  - A **15% discount** is applied to the remaining available days.

  - If another **3-night booking** is received, the occupancy rate increases to **40%**, and the discount is **reduced to 5%**.

  - As occupancy increases, **discounts decrease**—ensuring optimal pricing as demand shifts.

## **How to Set Up Occupancy-Based Adjustments in PriceLabs**

1. On the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click **Review Prices** on the desired listing, then click **Edit** under Customizations.
2. **Under **All Customizations**, select Occupancy-Based Adjustments **and turn on the toggle.

  1. If the toggle is **off**, the **Default Profile **or **Market-Driven** is applied.

3. **Select a profile** and click **Finish Profile** and **Save Changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn01c18018b86e8a4fa53938bc4e8018e70611afb1ddaa3d298128017c24f1c11032537d589dac8a885ef45911d0e3c8e4?inline=true)
**

### **Available Profiles
**

1. **Market-Driven** - The default setting which dynamically applies pricing adjustments (discounts or premiums) based on your occupancy compared to market occupancy.
  1. If your listing's occupancy is higher than market, then expect a premium, otherwise a discount.

  2. Applies occupancy based adjustments for the next 60 days. Discounts are capped at 20%, and premiums as capped at 15%.
![image](https://help.pricelabs.co/galleryDocuments/edbsna51372d6da084e9969399fe84d84e89941bdc6af010c0206b0b19cd67e0e6b628e1a7b51fadcc0e620f173095e424674?inline=true)

2. **Aggressive **– Applies higher discounts and premiums than the default settings, with discounts going up to 30% in certain day ranges. Many users have tested this and reported great results.
3. **Step Last-Minute Discount** – Allows you to set a step-wise last-minute discount instead of a continuous one. Please note that when using this approach to set up Last Minute Discount, standard occupancy-based adjustment logic will not apply. Also, please ensure to turn off the Last-Minute Prices features so they do not overlap.
4. **Far-Out Premium** – Designed to increase prices for dates far in advance, helping to maximize revenue from early bookings.
5. **Super Aggressive Discounting** – A more extreme version of the Aggressive profile, applying higher discounts. Ideal for markets with very low occupancy rates.
6. **Custom **– Any of the above profiles can be modified and saved as a custom option. If you edit and save one of the existing templates, it will be marked as "Custom." Alternatively, you can create a new custom profile.

7. **PriceLabs Default **– Uses our standard settings. You can use it as-is or modify it to better suit your needs. (Only available if you are still in the old Algorithm)

### Creating and Managing Custom Profiles

In addition to modifying the existing profiles, users can create and save new custom profiles when applying on OBA. Here's how:
1. Click “**Create New Profile**” when applying Occupancy-Based Adjustments.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7ce3a61762108b4c93f41ccb18be7df00852895795e4c02241ac1c6d24ae6ba2cb9b1a6f9b318743a690bd8015f511fa?inline=true)

2. A table will open **pre-filled with current applied values**, which can be edited as needed.
3. Enter a name for the profile and click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7ce3a61762108b4c93f41ccb18be7df0bd168da34a794f5441e7d630f6ae33016cb6a0a8dbc37690fd5723f8b705a885?inline=true)

4. Once saved, the profile will appear in the drop-down and can be applied across all levels : **listing, subgroup, group, and account.**
5. If changes are made to the profile later, an **Update Profile** option will appear.
**Note: **Updating a profile will automatically apply the new settings to all listings or groups where the profile is in use.

### Customization Tips

- Want to **add a far-out premium** to an existing profile? Use the **"Add Column"** feature to include additional date ranges.

- Ensure that:

  - Each **day range** is smaller than the preceding one (e.g., **0<15, 16<30, etc.**).

  - Each **occupancy percentage** in the left column is smaller than the preceding ones.

  - Adjustments stay within **-50% to +500%** of base pricing.

Disabling
## Occupancy-Based Adjustments for Multi-Unit Listings

For listings with multiple units (e.g., 8 identical rooms or apartments under one listing), **Occupancy-Based Adjustments **are calculated across the **combined occupancy of all units**, not per unit or per day individually.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9e13db2b2532543c2aff929fde3192c02203605f81834a17c14769ff1a553332c076df17a38520595d026c0b72d4a859?inline=true)

This means the system looks at the total number of booked nights versus total available nights across the entire date range, then applies the relevant adjustment.

**Example:**

- If a listing has 8 units

  - Date range: **18–19 September** (2 days × 8 units = 16 total nights)

  - Booked units for these nights: **11
**
  - Combined occupancy: **11 ÷ 16 = 69%
**
  - **69%** would be the occupancy percentage considered for the Occupancy Based Adjustments

## **Turning Off Occupancy-Based Adjustments for Specific Listing
**

If you **don’t** want automatic price adjustments based on occupancy, select the **“No Occupancy-Based Adjustment”** option from the drop-down menu. This ensures that **discounts and premiums will not be applied**, even by default.

1. On the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click **Review Prices** on the desired listing, then click **Edit** under Customizations.
2. **Under **All Customizations**, select Occupancy-Based Adjustments **and turn on the toggle.

3. Select **No Occupancy-Based Adjustment** and click **Save Changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn1f2ad329700ef75deaf50415d36df87e79dfc1cd599c2577843312d724fa7fbcf38d05b92e3185e475d9e83a2913b12a?inline=true)
**

## **Turning Off Occupancy-Based Adjustments for Accounts or Group**

1. Click on **Dynamic Pricing **at the top row and choose "**[Customizations](https://app.pricelabs.co/customization)**" from the dropdown

2. Navigate to "**Accounts**" or "**Groups**" then click the "**Edit**" button on the Account or Group panel

3. Go to the **All Customizations** tab and enable the toggle for **Occupancy-Based Adjustments**
4. Select **No Occupancy-Based Adjustment** and click **Save Changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn763b743865dfad3147308bac1c4c8aedd17a1fe8e312bbcb91bdb2492af693e5559cc28f041bc121b7fbfb59b42fbcce?inline=true)
**

## **Important Notes**

- Occupancy is calculated **at the listing level**, not across your **entire portfolio**.

- Adjustments **stack** with other pricing rules (seasonality, day of the week, event/holiday factors, etc.).

- Prices will **never** go below your **minimum price** or above your **maximum price**.

- If you apply a **fixed price override**, those prices take priority, and occupancy-based adjustments **will not** apply.

- All values in the table are adjustable—you can set your own **day ranges** and **% adjustments** based on your targets.

- **Blocked dates** are treated as booked when calculating occupancy **except for these PMS/Channel Managers**:

  - AB Apartment Barcelona, AdvanceCM, Amenitiz, Apaleo, aPerfectStay, Avaibook, Avantio, Ayrton, Barefoot, BBPlanner, Beds24, BetterHotel, BookingAutomation, BookingExperts, Bookingmood, BookingSync, Brightside, Ciaobooking, CiiRUS, Cloudbeds, Deskline, Direct, E4jconnect/VikBooking, Easy Rent It, Elina PMS, Escapia, FNS Rooms, Freeonlinebooking, Galaxy Hotels, GraceSoft, Guestwisely, Guesty, Helpbookme, Homeresa, Homhero, Hospiria, Hospitable, Host, OkupAI, Hostaway, Hostex, Hostfully, Hostify, HostPlatform, Hosttools, HotelAvailabilities, Hotel Link, HotelGest, Icnea, iGMS, Interaction Booking Manager, Kross Booking, Lavanda, LMPM, Lodgify, Lodgix, Loggia, Luxico, Mews, MiniHotel, My Bookings, MyRent, NewBook, Oasis Rentals, Octorate, OwnerRez, Pass The Keys Connect, Previo, QloApps Channel Manager, Quovai PMS, RentalReady, Rentlio, ResNexus, RezStream, RMS Cloud, RNS, SabeeApp, SearchAndStay, SmartOrder, Smoobu, Stays, Streamline, Suches Vacations, SuiteClerk, SuperControl, The Host Hub, Think Reservations, Track, Vanio AI, VR Bookings, VRM, WA Checkin, Woodoo, and Zeevou.

## **Turning Off 'Market-Driven' Occupancy-Based Adjustments (OBA) for Specific Listing
**

If you have landed at this section after our email to disable the new & improved "Market-Driven" option for OBA customization, you can follow the below steps -

1. On the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click **Review Prices** on the desired listing, then click **Edit** under Customizations.
2. **Under **All Customizations**, select Occupancy-Based Adjustments **and turn on the toggle.

3. Select **PriceLabs Default** and click **Save Changes
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn47682e2ea3657a9a5a72b525eb046353aff8328d5b2082a8449baa5d8f02d2c3824d3d2c69dd94be969b3858e0c6890c?inline=true)**
****
****IMPORTANT NOTE: **Do not select "No Occupancy Based Adjustment" unless you really want to turn off the OBA factor, which we do not recommend as its one of the critical pieces of the algorithm.
**
**
## **Turning Off 'Market-Driven' Occupancy-Based Adjustments (OBA) for **Accounts or Group

If you have landed at this section after our email to disable the new & improved "Market-Driven" option for OBA customization, you can follow the below steps -

1. Click on **Dynamic Pricing **at the top row and choose "**[Customizations](https://app.pricelabs.co/customization)**" from the dropdown
2. Navigate to "**Accounts**" or "**Groups**" then click the "**Edit**" button on the Account or Group panel

3. Go to the **All Customizations** tab and enable the toggle for **Occupancy-Based Adjustments**
4. Select **PriceLabs Default** and click **Save Changes
**
**![image](https://help.pricelabs.co/galleryDocuments/edbsn11f94a9496ddb3828ec1942c23a0d2c6d0083f3446923c20291bba7c5978ab45b3a5823fc675cc41c1120d349e39bf82?inline=true)
****
****IMPORTANT NOTE: **Do not select "No Occupancy Based Adjustment" unless you really want to turn off the OBA factor, which we do not recommend as its one of the critical pieces of the algorithm**
**
## **Video
**
**
****
**
