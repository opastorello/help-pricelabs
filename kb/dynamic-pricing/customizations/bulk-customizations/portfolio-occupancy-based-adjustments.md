---
title: "Portfolio Occupancy Based Adjustments"
permalink: "portfolio-occupancy-based-adjustments"
article_id: "388498000006733223"
source: "https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments"
category: "dynamic-pricing/customizations/bulk-customizations"
updated: "2026-07-30"
created: "2019-12-19"
tags: "portfolio occupancy based adjustm, poba, aggressive, agressive"
---

# Portfolio Occupancy Based Adjustments

This feature smartly adjusts your prices based on the **daily occupancy levels **of a listing, room type, or group of listings. It’s especially powerful for multi-unit properties—such as hotels, apartments, hostels, or portfolios of short-term rentals—where occupancy shifts happen frequently. The goal is to respond to daily occupancy levels across different booking windows, optimize pricing decisions, and help you maximize revenue.

## Why this matters

Properties that don’t adjust pricing based on their internal occupancy levels risk overpricing on low-occupancy days and underpricing when demand is high. This can lead to missed bookings, unnecessary revenue loss, and uneven performance across units.

## How It Works

### At the Listing or Room-Type Level
This feature can be applied at the listing level or the room-type level. PriceLabs uses the occupancy data for that specific unit type to apply percentage-based price adjustments within the defined booking windows. This setup is well-suited for multi-unit properties—such as hotels, apartments, or hostels—that prefer adjusting prices based on the occupancy levels of each room type or unit type.
**
****Criteria: 
**

This feature can only be applied to multi-unit listings or room types with multiple rooms. It cannot be applied to single-unit listings or room types, as their occupancy fluctuates between 0% and 100%, which can result in unstable pricing adjustments.

1. For multi-unit listings or room types with 2–4 rooms, the feature still applies, but its impact may be limited because each booking significantly shifts occupancy levels.
2. The setting delivers the most consistent results when the unit or room count is five or more units.
**Example:
**

**Table 1**: Portfolio Occupancy-Based Adjustment Profile
![image](https://help.pricelabs.co/galleryDocuments/edbsn299aae6cdfdf5e994fd12fecb97f724dbc16b2c76f680654b77700cac311a9d29775ee6d48fba897693eec2a60578b2c?inline=true)

**Table 2**: Occupancy and pricing adjustments across different booking windows.
![image](https://help.pricelabs.co/galleryDocuments/edbsn10db27cb4300dea863ab040d722e3446a8a098ae301d2d14983ee0b202ca666f8f19ac53df09a39ea734b0506c83af9e?inline=true)

If the Standard Double room type is already at 97% occupancy on Day 0, a 15% premium may be applied to capture high demand. Conversely, if occupancy on Day 15 is only 27%, the system may automatically reduce prices by -10% to boost pickup.

### At the Group Level

This feature can also be applied at the group level, where the system uses the combined occupancy across all listings or unit types in the group to drive occupancy-based pricing adjustments.
This setup is ideal for:
1. Portfolios of listings, where pricing becomes more effective when driven by the combined occupancy of the group of listings.
2. Multi-unit properties—such as hotels, apart-hotels, and hostels—that want to track and react to occupancy at a group level (across similar room types or even all room types in a property) to apply unified, occupancy-based pricing.
**Example 1: ****Applied to a portfolio of listings**

Table 1: Portfolio Occupancy-Based Adjustment Profile
![image](https://help.pricelabs.co/galleryDocuments/edbsnc96f850baeb48a05a825cf6ee9a494de3074440d97a8f708044586bf4828ac211f3e68f0f93b76bd5b95f5c6e643ec26?inline=true)
Table 2: Occupancy data for a portfolio of 5 listings over the next 10 days![image](https://help.pricelabs.co/galleryDocuments/edbsnf578e4c4a4580db11e00d6cac1895b7626760025f9f55d6d7a4a34e3966761e357e9adcb9d8a49c8c7ac8caec88be05a?inline=true)

If occupancy on Day 0 is only 20%, a 25% discount may be applied. Conversely, if Day 5 is already 80% booked, the system may increase prices by 10%. These dynamic changes help you fill gaps and maximize earnings where demand is high.
**Example 2: Applied to a group of room types
**Table 1: Portfolio Occupancy-Based Adjustment Profile
![image](https://help.pricelabs.co/galleryDocuments/edbsn299aae6cdfdf5e994fd12fecb97f724d3f9b931d3e434d7459722fa41acf2a58d11eb3d8ec73da12be913808bbc13c9e?inline=true)
Table 2:  Occupancy and pricing adjustments across different booking windows.
![image](https://help.pricelabs.co/galleryDocuments/edbsn11c1ce2e5e4c83bbf06ee24ca2ee2f5aa38f4c32d78b818f25a85d3031c459a048e35fc48f966803cd3b47ba2d32b1e7?inline=true)

Occupancy for the group is calculated by considering all booked and available rooms across every room type included in the group. Based on this unified occupancy value, pricing adjustments are automatically applied.

## How to Set It Up

### At the Listing or Room-Type Level

1. Navigate to **Pricing Calendar** → **Customizations **→ **Edit**

2. Under **All Customizations**, enable **Portfolio Occupancy-Based Adjustment**

  1. If hotel mode is ON, this feature will appear as **Multi-Room Occupancy-Based Adjustment**

3. Select **All Days** if you prefer to apply the same rule for everyday of the week or **Weekend/Weekday** **Specific **if you prefer to have different rules for Weekends and Weekdays.
4. Select your preferred profile or click "**Edit Profile**" to create your custom settings

  1. If you selected **Weekend/Weekday Specific**, you will need to clean the **Edit Profile icon** under **Weekday **and **Weekend** to set them up separately
![image](https://help.pricelabs.co/galleryDocuments/edbsnf7898b7ce1c552c82123c9f07ee6946d0689d6a77d16540236c3ec2ab6e969fc8f4391e0c443d35047c995d37b30b1a9?inline=true)

5. Click **Save Changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn8702fad01bac6338b505ddc94c29ecfb57e7d341189a6917a789b2ff8de6bc3e26ad9f4d1a70cc89d413a1f716a841cd?inline=true)
**

### At the Group Level

1. Navigate to Dynamic Pricing → [**Customizations**](https://pricelabs.co/customization)**
**
2. Go to the **Groups **tab, and click "**Edit**" on your preferred group customization

3. Under the **All Customizations** section, select and enable the toggle for **Portfolio Occupancy Based Adjustment
**
  1. If** hotel mode is ON**, this feature will appear as** Multi-Room Occupancy-Based Adjustment**

4. Select **All Days** if you prefer to apply the same rule for everyday of the week or **Weekend/Weekday** **Specific **if you prefer to have different rules for Weekends and Weekdays.
5. Select your preferred profile or click "**Edit Profile**" to create your custom settings

  1. If you selected **Weekend/Weekday Specific**, you will need to clean the **Edit Profile icon** under **Weekday **and **Weekend** to set them up separately
![image](https://help.pricelabs.co/galleryDocuments/edbsn58473487a35c7c1b43f014e2f7fefcd42e1d0f669bbe16fd15c763c30cc90647ee63a356d689b6d28a1bffa225962600?inline=true)

6. Click **Save Changes**
![image](https://help.pricelabs.co/galleryDocuments/edbsn94058b6d30947461a59fb82698515bf057dd787fafe16962aa9f17b5e424b6c90d3e021fdbca76b2e3186af3c7919009?inline=true)

### Available Profiles

PriceLabs provides pre-filled pricing profiles tailored to different booking window ranges. These give you a strong starting point, but you can also choose Custom to create a profile that fits your pricing strategy.

1. Short Booking Window: Targets 50% occupancy between 11–20 days out
2. Medium Booking Window: Targets 50% occupancy between 16–30 days out
3. Long Booking Window: Targets 50% occupancy between 31–60 days out
4. Custom: Allows full customization of booking windows and adjustments
5. None: Disables this feature (same as turning the toggle OFF)

### Rules to Remember

- Day ranges must increase sequentially (e.g., 0–15, 16–30, etc.)
- Each occupancy band must correspond to a smaller price adjustment than the one before it
- Adjustments must fall between **-50%** and **+500%**
- These percentages are layered on top of all other pricing logic and customizations.

- If you wish to add shorter intervals, thus more rows and columns, you can simply click the ![image](https://help.pricelabs.co/galleryDocuments/edbsn082dee4331bffe21b19b0089b2cf1025bb3006f91eeb5dfbf7b0c18c85f586b26817c09eee5ff3581c9c8d22723b92b2?inline=true) button on the last column/row.
![image](https://help.pricelabs.co/galleryDocuments/edbsnaf67054972b814180d66d7c4f49f935a705d77b79ffa74ceb964b2bb3fe32c67cd09712a188083b0ff2169e1f5b63e6c?inline=true)

## Notes

- Occupancy is calculated as the average across the listings in a group for each date
- Adjustments layer on top of PriceLabs’ algorithm and your other customizations
- Final prices will never go below your set Minimum Price or above your Maximum Price
- Fixed Price Overrides (listing level) and % of base price overrides (group/account level) will take precedence over occupancy-based pricing
- All values in the adjustment table can be customized
- Blocked dates are considered booked unless you're using one of the following PMS/channel managers:
  - AB Apartment Barcelona, AdvanceCM, Amenitiz, Apaleo, aPerfectStay, Avaibook, Avantio, Ayrton, Barefoot, BBPlanner, Beds24, BetterHotel, BookingAutomation, BookingExperts, Bookingmood, BookingSync, Brightside, Ciaobooking, CiiRUS, Cloudbeds, Deskline, Direct, E4jconnect/VikBooking, Easy Rent It, Elina PMS, Escapia, FNS Rooms, Freeonlinebooking, Galaxy Hotels, GraceSoft, Guestwisely, Guesty, Helpbookme, Homeresa, Homhero, Hospiria, Hospitable, Host, OkupAI, Hostaway, Hostex, Hostfully, Hostify, HostPlatform, Hosttools, HotelAvailabilities, Hotel Link, HotelGest, Icnea, iGMS, Interaction Booking Manager, Kross Booking, Lavanda, LMPM, Lodgify, Lodgix, Loggia, Luxico, Mews, MiniHotel, My Bookings, MyRent, NewBook, Oasis Rentals, Octorate, OwnerRez, Pass The Keys Connect, Previo, QloApps Channel Manager, Quovai PMS, RentalReady, Rentlio, ResNexus, RezStream, RMS Cloud, RNS, SabeeApp, SearchAndStay, SmartOrder, Smoobu, Stays, Streamline, Suches Vacations, SuiteClerk, SuperControl, The Host Hub, Think Reservations, Track, Vanio AI, VR Bookings, VRM, WA Checkin, Woodoo, and Zeevou.

- Only listings with the Sync Switch ON are considered when calculating group occupancy

If listings within a group have different pricing windows, the shortest window is used for occupancy calculations (this refers to how far in advance PriceLabs sends rates)
