---
title: "Hotels - Default Customization"
permalink: "hotels-default-customization"
article_id: "388498000445720967"
source: "https://help.pricelabs.co/portal/en/kb/articles/hotels-default-customization"
category: "dynamic-pricing/pricelabs-for-hotels"
updated: "2026-02-11"
created: "2026-01-07"
tags: "hotels, default customization"
---

# Hotels - Default Customization

Once your** **[**initial setup**](https://help.pricelabs.co/portal/en/kb/articles/setting-up-hotel-listings-in-pricelabs) is complete, PriceLabs automatically optimizes your prices using smart default settings—so you can start seeing results right away.

These defaults are powered by hotel market data and your property’s own performance, such as occupancy levels and booking windows, to intelligently apply the premiums and discounts. Below are the five default customizations and their applied values that work together to automatically optimize your rates.

1. [**Demand Factor Sensitivity****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#2_Demand_Factor_Sensitivity)
  1. [**Customize Pricing Data Source****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#2a_Customize_Pricing_Data_Source)
  2. [**Customize Hotel Comp Set ****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#2b_Customize_Hotel_Comp_Set)

2. [**Seasonality****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#1_Seasonality_Factor_Sensitivity)
3. [**Multi-Room Occupancy Based Adjustment ****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#3_Multi-Room_Occupancy_Based_Adjustments)
4. [**Booking Recency Factor ****
**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel#6_Booking_Recency_Factor)

## 1. Demand Factor Sensitivity

Optimizes pricing based on demand spikes such as holidays or major events.
**Default value: ****Recommended** — balances higher last-minute rates with smart early-booking prices to maximize revenue.

### 1.a. Pricing Data Source

Controls which market data influences your pricing.
**Default value: ****Mostly Hotel** — prices primarily against nearby hotels (90%) while lightly factoring in short-term rentals data (10%) for broader demand signals.
### 1.b. Hotel Comp Set

Define which competitor hotels influence your price recommendations.
**Default value:**** PriceLabs Defaults **— uses pricing data from 10+ nearby hotels when generating recommendations.
## 2. Seasonality

Adjusts pricing based on how seasonal your market is.
**Default value:**** Conservative** — ideal for hotels, helping secure early bookings at stable, reliable prices.
## 3. Multi-Room Occupancy-Based Adjustment

Dynamically adjusts prices based on daily occupancy across booking windows to maximize revenue.
**Default value: ****Medium Booking Window** — targets 50% occupancy between 16–30 days before check-in.
## 4. Booking Recency Factor

Boosts bookings for room types that haven’t been booked recently.

### Default value:

1. By default, applies only to the next 30 days in the calendar

2. 5%–15% linear discount based on how long it’s been since the last booking (starts at 5% after 15 days, up to 15% after 45 days)

### Triggered when:

1. No bookings in the past 15+ days

2. Reservation data is less than 3 days old

3. Listing has been syncing with PriceLabs for at least 7 days

4. One of the following:

  1. Listing Occupancy < 10% in the next 30 days

  2. Listing Occupancy < 80% of Market Occupancy and below 70% overall

## Want more control?

You can fine-tune your strategy anytime using [**Pricing Customizations**](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel). These let you adjust pricing based on occupancy, demand signals, and data sources, and can be applied at the room type, group, or account level—giving you more flexibility.
