---
title: "Intra-day Portfolio Occupancy-Based Adjustments"
permalink: "intra-day-portfolio-occupancy-based-adjustments"
article_id: "388498000454420215"
source: "https://help.pricelabs.co/portal/en/kb/articles/intra-day-portfolio-occupancy-based-adjustments"
category: "dynamic-pricing/pricelabs-for-hotels"
updated: "2026-05-08"
created: "2026-01-20"
---

# Intra-day Portfolio Occupancy-Based Adjustments

Intra-day Portfolio Occupancy-Based Adjustments is an extension of [**Portfolio Occupancy-Based Adjustments**](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments). It allows properties to apply different premiums or discounts at different times of the day based on occupancy—specifically for today (Day 0) and tomorrow (Day 1).

This helps capture last-minute bookings and reduce unsold rooms.

## Why it matters

1. Many properties see demand change throughout the day. Guests may extend their stay earlier in the day, while later in the day properties often need to offer discounts to fill remaining rooms.

2. When the same price adjustments (discounts or premiums) are applied across all these demand changes—and prices are updated only once a day—properties can’t react in time. This results in missed opportunities to apply premiums to bookings that come in earlier in the day or to offer timely last-minute discounts later in the evening.

3. Intra-day Portfolio Occupancy-Based Adjustments puts you in control. By applying different discounts or premiums at different times of the day for today and tomorrow, you can optimize every room night, capture last-minute demand, and unlock more revenue—especially in fast-moving, short booking-window markets.

## Before You Start

1. Please read about [**Portfolio Occupancy-Based Adjustments**](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments) first.
2. Please note that this feature works based on the sync timings configured under [**Additional Syncs**](https://help.pricelabs.co/portal/en/kb/articles/timed-sync#Scheduling_Multiple_Daily_Syncs), and will be available if you have subscribed to one or two Additional Syncs. Each additional sync is priced at $1 per listing per month. Also, [**Additional Syncs**](https://help.pricelabs.co/portal/en/kb/articles/timed-sync#Scheduling_Multiple_Daily_Syncs) should be enabled for 'All Listings / All Room Types'.

## How to set it up

### 1. Enable Intra-day POBA
Go to Portfolio Occupancy-Based Adjustments and enable “Enable Intra-Day Multi-Room Occupancy-Based Adjustments.” Once enabled:

1. The booking window splits into Day 0 (today) and Day 1 (tomorrow) with sync time slots

2. All other booking windows automatically start from Day 2 onwards

![image](https://help.pricelabs.co/galleryDocuments/edbsn75136d0263210508a84f6e8b72279f9c6a62f4ac808eba5d625f3868f7d32f5fc56516830273332ce87cb55d7dd31f7d?inline=true)

### 2. Review sync time slots
Intra-day pricing uses the same times configured in [**Sync Settings**](https://help.pricelabs.co/portal/en/kb/articles/timed-sync#Scheduling_Multiple_Daily_Syncs).

1. If one additional sync is subscribed → Shows 2 time slots (Scheduled Sync + 1 additional sync)

2. If two additional syncs are subscribed → Shows 3 time slots (Scheduled Sync + 2 additional syncs)

**Important:**

1. Set these times carefully based on when your demand shifts and when you want prices to react to occupancy changes.

2. Time slots are displayed from right to left, starting with the earliest time of the day

3. If sync times are updated in Sync Settings, the time slots here update automatically

![image](https://help.pricelabs.co/galleryDocuments/edbsnc73a691e3d48e38af9138b6513092fdaf917d5cbc8a60c92038259da03958ed46ba93a25435b8c8cd0e06287c4fd3947?inline=true)

### 3. Configure price adjustments

1. Using PriceLabs profiles: Discounts or premiums for Day 0 and Day 1 are auto-filled for each profile.

2. Using Custom profiles: The Short Booking Window value is pre-filled by default. You can edit and save values based on your pricing strategy.

## How it works

Once enabled, Intra-day Portfolio Occupancy-Based Adjustments runs alongside your existing Portfolio Occupancy-Based Adjustments.

1. For Day 0 (today) and Day 1 (tomorrow), PriceLabs applies the configured intra-day premiums or discounts and syncs prices at the configured time slots.

2. For Day 2 and beyond, your regular Portfolio Occupancy-Based Adjustments continue to apply.

In short, Intra-day Portfolio Occupancy-Based Adjustments takes priority for today and tomorrow, while existing Portfolio Occupancy-Based Adjustments governs the rest of the booking window.
