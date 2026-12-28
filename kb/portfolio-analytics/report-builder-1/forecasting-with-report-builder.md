---
title: "Forecasting with Report Builder"
permalink: "forecasting-with-report-builder"
article_id: "388498000381755540"
source: "https://help.pricelabs.co/portal/en/kb/articles/forecasting-with-report-builder"
category: "portfolio-analytics/report-builder-1"
updated: "2026-10-15"
created: "2025-09-09"
---

# Forecasting with Report Builder

You can now use Report Builder to forecast future rental revenue and occupancy for your listings. This helps you make smarter business decisions by giving you a better idea of what to expect in the months ahead.
## Key Features

1. **New Forecasting Template**: There’s a new “Forecasting” template available in Report Builder.
2. **Key Forecasts**: You can now see predictions for:
  1. Adjusted Occupancy

  2. Paid Occupancy:

    1. Forecasted Paid Occ %

    2. Forecasted Paid Occ % YoY Diff

  3. Rental ADR Forecast :
    1. Forecasted Rental ADR
    2. Forecasted Rental ADR YoY Diff
    3. Rental ADR Forecast vs. Goal Diff

  4. Rental RevPAR Forecast:
    1. Forecasted Rental RevPAR
    2. Forecasted Rental RevPAR YoY Diff
    3. Rental RevPAR Forecast vs. Goal Diff

3. **Which Listings Are Supported?**
  1. All **Single-Unit listings** 

  2. All **Multi-Unit properties.**
  3. Listings that are **actively syncing
**

4. **Forecast Timeframe**: Predictions cover ****future dates for which we** generate prices (based on your PMS)**.
5. **Update Frequency**: Forecasts are updated weekly,** every Monday**.
6. **View Levels**: You can view the forecast for one or more listings
  1. By individual listing

  2. By group or sub-group

  3. At the full account level

## How to Access Forecasting Functionality

1. Head to **Portfolio Analytics** → [**Report Builder**
](https://app.pricelabs.co/report-builder)
2. Under **Report Templates**, ensure that you are on **All Templates **or** PriceLabs Templates**
3. Click **Forecast Rental Revenue & Occupancy
![image](https://help.pricelabs.co/galleryDocuments/edbsn751a3c0239475576a6f76409f4fafb0c28146f4c4d60a1d7e68e88735a7428264085dd4ce796990a7c2406b69e3fb869?inline=true)**

## Customizing Your Report

### Selecting the Date Range

You can set the time frame or a specific date range for your report in the **Stay Date Range** section.
![image](https://help.pricelabs.co/galleryDocuments/edbsne76faca10a841da71c1f0f95f1d78e35dcb525e8bc4f1f5ed8995a113628dd30a98d07ffd337c47a1feb63dae226347b?inline=true)
### Filtering Listings to Add to the Forecast

To select which listings or set of listings to include in your report**,** you can apply listings filters like elsewhere in PriceLabs. 
![image](https://help.pricelabs.co/galleryDocuments/edbsnc3708deb32791e1544f36facfa886749949845ca9229feb2aa60bad01ad8c7c976e210aeebdbcf42af42525c58ec6ee7?inline=true)

## How the Forecast is Generated

The goal is to predict potential revenue by combining:

1. Historical booking data

2. Pricing logs

3. Market demand and occupancy trends

A machine learning model is used to understand how different factors impact bookings, such as:
1. Minimum stay rules
2. Weekends vs weekdays

3. Orphan gaps

4. Holidays and seasonality

5. Market demand

6. Past booking patterns

For each future date, the model estimates the likelihood of a booking. These predictions are then adjusted using:
1. Listing-level pacing (if available)

2. Market-level pacing (if listing data is limited)

Revenue is calculated by combining:
1. Predicted demand

2. Adjusted pricing signals using current and past ADRs

Why we use uncustomized price instead of recommended price:
1. For far-out dates, recommended prices may include higher premiums. In reality, bookings often happen later when prices adjust downward
2. Using recommended prices directly can overestimate revenue

3. That’s why we use uncustomized prices (market-driven baseline) and further adjust them using past and current ADR trends for better accuracy.

The forecast can be generated live in Report Builder for syncing listings. After that, it automatically gets refreshed every week.
## Accuracy of the Forecast

- **Timeframe:** The forecast is **more accurate for ****the next few months** than for those further out.

- **Historical Data: **While not required, ha**ving last year's reservation data available makes the forecast more accurate**, as it provides the model with a more robust baseline for its predictions. If your last year's bookings are not showing in PriceLabs, you can upload them by following [Upload Reservations Using CSV in Portfolio Analytics](https://help.pricelabs.co/portal/en/kb/articles/upload-reservations-using-csv-in-portfolio-analytics).
