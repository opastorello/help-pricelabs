---
title: "Combined Listings"
permalink: "combined-listings"
article_id: "388498000221402228"
source: "https://help.pricelabs.co/portal/en/kb/articles/combined-listings"
category: "dynamic-pricing/manage-listings"
updated: "2026-09-01"
created: "2024-05-10"
tags: "sublisting, combined listings, same property, portfolio analytics"
---

# Combined Listings

**Combined Listings** allow you to group related listings—such as separate units within a large house or connected properties—into a single entity to improve the accuracy of Portfolio Analytics in PriceLabs. This is especially helpful for setups where a property can be rented as individual units or as a combined unit.

## Before You Start

- Combined Listings is a **free feature** in PriceLabs.

- It **only impacts [Portfolio Analytics](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-integrations)**, not Dynamic Pricing.

- This feature is available only by request. If you don’t see the Combined Listings tab in the [**Manage Listings**](https://pricelabs.co/mappings) page, contact [support@pricelabs.co](mailto:support@pricelabs.co) to have it enabled.

- Combined Listings can co-exist with **Multi-Unit Mapping**. A listing can be part of both setups if needed.

- Please also check [**How Metrics In Portfolio Analytics are Calculated Depending Selection Scenario**](https://help.pricelabs.co/portal/en/kb/articles/how-metrics-in-portfolio-analytics-are-calculated-depending-selection-scenario) for mapped and combined listings.

## Benefits of Combined Listings

- If you have your listings setup in the way in which **a house is broken into individual units** and then listed on Airbnb, OR if individual units are combined and sold as another listing, then you can consider using **Combined Listing** setup in PriceLabs.

- Understand true performance metrics for properties rented as individual units and as a group

- Improve decision-making by viewing occupancy, ADR, and other KPIs more accurately

- No additional cost to use this feature

## Combined Listing Types

- **Combined Listing**: A listing that represents the full property setup (e.g., an entire home or multiple units combined)

- **Sub-Listings**: The individual listings that can be booked separately (e.g., rooms or 1BR units)

### **Example 1:**
A 3-bedroom house is listed as:
- *Listing A*: 1 room

- *Listing B*: 2 rooms

- *Listing C*: Full 3BR house

Here, *Listing C* is the Combined Listing; *A* and *B* are Sub-Listings.
### **Example 2:
**
Two 1BR units connected by a door are listed as:
- *Listing A*: First 1BR

- *Listing B*: Second 1BR

- *Listing C*: Combined 2BR

*Listing C* is the Combined Listing; *A* and *B* are Sub-Listings.

## Setting up Combined Listings in PriceLabs

1. Log into PriceLabs and go to **[Manage Listings](https://pricelabs.co/mappings)** → **Combined Listings** tab.

2. Click **Combined Listing**, select your Combined Listing and its Sub-Listings.

3. Click **Combined Listing**.
![image](https://help.pricelabs.co/galleryDocuments/edbsneaf2f71e5b95203c32c90f823a89751722d30156cbd95cb6bef44df54f2ed34a6006796e301d134e5ed9cc2edf464301?inline=true)
Once the listings are combined, you can see the which one is the combined listing and which ones are the sub-listings on the page.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9ec097d744bef2d6410155615fc7ded632892c5c91ae281d97151428051bb8b2b958dc2caccc0175eda2f55f43c5924d?inline=true)

## Rules & Requirements for Mapping

- The listing with larger number of bedrooms should be kept as the Combined Listing. This means, there can only be 1 combined listing in the combined group.

- Sub-listings should be within 500 meters of the Combined listing. In this case, you will only see the options which satisfy this criteria in the drop-down.

- Sub-listings category should be smaller than Combined Listing's category.
For example: Entire Property (Combined Listing) =  Main House (Sub-listings) + Guest house (Sub-listings) 
**Notes:**
  - A listing can be a sub-listing of multiple combined groups. For example: 

    - Entire Property (Combined Listing) =  Main House BR 1 (Sub-listings) + Main House BR 2 (Sub-listings) + Guest House BR 1 (Sub-listings) + Guest House BR 1 (Sub-listings), and 

    - Main House (Sub-listings) = Main House BR 1 (Sub-listings) + Main House BR 2 (Sub-listings), and
    - Guest house (Sub-listings) = Guest House BR 1 (Sub-listings) + Guest House BR 1 (Sub-listings)

  - **Limitation**: A combined listing **cannot **be a sub-listing (or vice-versa). 
For example:
    - Entire Property (Combined Listing) = Main House (Sub-listings)  + Guest house (Sub-listings), and also have

    - Main House (Combined Listing) = Main House BR 1 (Sub-listings) + Main House BR 2 (Sub-listings) or 
Guest House (Combined Listing) = Guest House BR 1 (Sub-listings) + Guest House BR 2 (Sub-listings)
This makes the Main House and Guest house both a Combined Listing and Sub-listings, which is not allows in this mapping.

- The combined listing, and the sub-listings should be of the same PMS or OTAs (eg. Airbnb, Vrbo)

- If any listing is hidden, you can include it in combined mapping, but PA will ignore that listing, and hence you won't be able to see the effect of the same. Please unhide a listing before including it in the combined mapping group.

## Using Portfolio Analytics with Combined Listings

1. Once mapping is complete, go to **[Portfolio Analytics](https://pricelabs.co/portfolio_analytics?layout_type=kpi)**.

2. Select all listings from the Combined Group to see the aggregated metrics.

  1. A message will indicate that Combined Listings are being accounted for in the metrics.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb1e37c0119f42730b05c2ef729ca72133980967218fa94be8865efa8cc970b90106e6c29831eb99c1064865fc9389dbb?inline=true)

## Understanding Metric Calculations

Lets understand how various metrics are calculated, using a hypothetical example as explained in the table below.
Scenario:      Listing A = 2Br
      Listing B = 1Br
      Listing C1 = 3Br

Here, Listing A, B are sub-listings, and Listing C1 is the combined listing. We considered reservations only for certain stay dates for explaining the concept
![image](https://help.pricelabs.co/galleryDocuments/edbsn3daba79e385480bec7692d0872d3bc5de7f58878b11f2abddb82f99442cf5b9ae81e624fff61be4378e8869b13f25ece?inline=true)

### Notes

1. For calculation, the Combined Listing is assumed to be made up of sub-listings. Hence the reservation for a Combined Listing is broken to two equivalent reservations of sub-listings

2. Occupancy is calculated as # Units / # Bookings

3. ADR is calculated as Average Daily Rate for booked units.

  1. Eg. 1 - for Mar 16, ADR is $50 because only one unit was booked for 1 night hence ADR is $50

  2. Eg. 2 - for Mar 19-21, ADR is $500 (because total revenue for 2 nights is $1000). That ADR is divided into two sub-listings ($250 each), hence the ADR of the whole unit is $250

4. LOS (Length of Stay) for case where sub-listings are booked is taken as mean of the two LOS

5. Booking Window (BW) for case where sub-listings are booked is taken as mean of the two BWs

>

## Generating Reports for Combined Listings

When generating reports for combined listings, keep in mind that reservations are broken down into their individual unit components. Because of this, combo listings will not appear as a single selection in reports. Instead, each unit within the combo listing is reported separately to ensure accuracy in reservation and revenue tracking.
