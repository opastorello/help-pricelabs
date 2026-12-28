---
title: "Revenue Estimator Pro Methodology"
permalink: "revenue-estimator-pro-methodology"
article_id: "388498000246851357"
source: "https://help.pricelabs.co/portal/en/kb/articles/revenue-estimator-pro-methodology"
category: "market-dashboards/revenue-estimator-pro"
updated: "2026-09-17"
created: "2024-08-17"
---

# Revenue Estimator Pro Methodology

The Revenue Estimator Pro (RE) by PriceLabs is a powerful tool designed to provide accurate and actionable revenue estimates for short-term rental (STR) properties. This article outlines the three key steps involved in arriving at these estimates: Data Collection, Data Cleaning, and Calculating Metrics. Each step is crucial in ensuring that the estimates are reliable and reflective of real market conditions.

## Data Collection

The first step in the RE methodology is data collection, which is foundational to the entire estimation process. To ensure a robust and representative sample, the tool starts by gathering data within a 15-kilometer radius of the target property, aiming to include at least 120 listings. If this threshold isn’t met, the search radius is expanded to 35 kilometers. This approach ensures that the data pool is both broad and relevant, capturing a wide range of properties in the area.

For larger properties, such as those with five or more bedrooms, the search criteria are further refined by including listings with a bedroom count of +/- 1 (only if less than 120 listings are of the given bedroom category are present). This adjustment helps in gathering more comparable data, which is essential for accurate estimates.

The data is collected for the last 365 days (1 year), ensuring that the estimates reflect the most recent market trends. For example, if you are generating an estimate on June 21, we'll use data from June 22 to June 30 of last year, the aggregate the data at the monthly level from July of last year to May of this year, and June 1 to June 20 of the same year.
To maintain quality, the number of active listings considered is capped at 350, and the number of inactive listings used is proportional to the active listings. 
## Data Cleaning

Once the data is collected, the next step is data cleaning. This step is crucial for removing inaccuracies and ensuring that the data used in the estimates is reliable. The process begins with analyzing daily property-level data. Any listings with extreme revenue figures, which are often due to scraping errors, owner blocks or other anomalies, are removed from the dataset.

After this initial cleaning, the data is aggregated to the property-monthly level. At this stage, an additional filter is applied: only property-monthly pairs where the listing was active for at least 75% of the month and blocked for no more than 50% of the month are retained. This filter ensures that the data reflects properties that were genuinely available and active in the market, rather than those that were listed sporadically or had significant downtime.

## Calculating Metrics (Revenue, ADR, Occupancy)

The final step in the RE methodology involves calculating the key metrics that users rely on: revenue, average daily rate (ADR), and occupancy. After the data has been cleaned and aggregated, it is grouped by month to derive the monthly metrics. These metrics are what users see on the RE tool's line charts, providing a clear view of how properties have performed over time.

The monthly metrics are then aggregated to derive annual metrics (mean or sum of monthly metrics), offering a broader perspective on the potential revenue for the year. This step is particularly important for users planning their STR investments, as it provides a comprehensive view of expected performance based on past data.

## Calculation

### How is the Estimate Calculated?
We calculate the estimates for Revenue, ADR, and Occupancy in a few steps:
1. **Daily Data**: We track daily data for each listing, including bookings and revenue earned.
2. **Monthly Data for Each Listing**: We summarize daily data into monthly totals for each listing, including revenue, occupancy, and ADR.
3. **Monthly Averages Across Listings**: We calculate the median revenue, occupancy, and ADR for all listings in the month.
4. **Yearly Data**: The monthly data is aggregated to calculate yearly totals for revenue, occupancy, and ADR.

### Why Don’t Revenue, ADR, and Occupancy Add Up?

While the calculations are done carefully, you may notice that **Revenue** doesn’t always equal **ADR × Occupancy**. This happens because:
- **Revenue** is calculated directly from daily data.
- **Occupancy** and **ADR** are averages over the month, so they don’t always maintain the exact relationship between these metrics.
This method ensures accurate reporting for each metric, but it means you can't always calculate revenue simply by multiplying ADR × Occupancy. Instead, each metric provides a separate summary, offering the most accurate picture for that level.

Example:
****************
********
********
****

****************
|  | Listing | ADR ($) | Occupancy (%) | Annual Revenue ($) |
|---|---|---|---|---|
|  | Listing A | 100 | 35% | 12,755 |
|  | Listing B | 80 | 70% | 20,440 |
|  | Listing C | 90 | 55% | 18,067 |
|  |  |  |  |  |
|  | Average | 90 | 53% | 17,087 |

If you calculate revenue using the **Average ADR** and **Average Occupancy**:

- Estimated Average Revenue=90 ×(53% ×365)=**17,410**
This estimate does not match the **actual average revenue** ($17,087).

### **Change for the New Airbnb Fee Structure
**
As hosts move to host only fee, their actual nightly rates on Airbnb will have the OTA fee baked in. Since market data reflects real guest facing rates scraped from Airbnb, it'll naturally show this same ~15% increase. 

## Conclusion

The Revenue Estimator Pro by PriceLabs employs a detailed and methodical approach to provide accurate revenue estimates for STR properties. By following the three key steps of Data Collection, Data Cleaning, and Calculating Metrics, the tool ensures that users receive reliable estimates that reflect real market conditions. However, it's important to remember that while these estimates are valuable, they should be considered as part of a broader strategy when evaluating STR properties.
