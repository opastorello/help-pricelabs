---
title: "Using Vrbo data for your dynamic pricing! "
permalink: "using-vrbo-data-for-your-dynamic-pricing"
article_id: "388498000043543073"
source: "https://help.pricelabs.co/portal/en/kb/articles/using-vrbo-data-for-your-dynamic-pricing"
category: "dynamic-pricing/price-calculations"
updated: "2026-09-14"
created: "2021-08-26"
tags: "data, vrbo, airbnb"
---

# Using Vrbo data for your dynamic pricing! 

After 2 years of tracking Vrbo booking trends, we're finally ready to put them to work. You can now opt in to have Vrbo data drive your dynamic pricing recommendations if you are in a Vrbo heavy market. We did want to add a few findings from out testing:
We default to using Airbnb data, and have found that switching to Vrbo data does not materially change your price recommendations in a Vrbo heavy market. This happens for a few reasons:

1. Many properties cross-list on both platforms.

2. The way we collect market data is by scanning listing calendars on Airbnb or Vrbo and inferring if unavailable dates are bookings or not. As a result, it doesn't matter where a booking comes from (either Airbnb, Vrbo , another OTA, or a direct booking!). When a booking is made, we see the dates disappear from the calendars, and then run our algorithms to filter out potential owner/maintenance blocks. If it looks like a booking, regardless of where it comes from, we consider it a booking!

3. Our algorithm looks at broader booking/occupancy trends in the market, and applies those trends on top of your base price ([**How Are the Price Recommendations Calculated?**](https://help.pricelabs.co/portal/en/kb/articles/how-is-pricing-calculated)). Though there are properties in each market which list only on Vrbo or Airbnb, the broader booking trends stay similar when a vast majority is listing on both OTAs.

## **Hang on - if the price recommendations don't change, should you bother switching to **Vrbo **data? Here are some helpful tips:
**

1. Switching to Vrbo might make sense if you are in a market that's heavily dominated by Vrbo (the image below shows some such markets - you can reach out to our team to inquire about your specific location!)
![image](https://help.pricelabs.co/galleryDocuments/edbsn1694f37f646ece77ae7dcbceaa39ce5c0d90b51fc902734e51cbd887cc32e9dca3500dce4c083ad634f31f195d3d54b1?inline=true)
2. Although the price recommendations might not change much, you might want to look at the comps in [**Neighborhood Data**](https://help.pricelabs.co/portal/en/kb/articles/listing-market-data) and compare prices against the market using Vrbo data. 

## Alright - if you want to make the switch, how do you switch over to using Vrbo data then?

The feature is only available on request, so please reach out to our support team at** [support@pricelabs.co](mailto:support@pricelabs.co)** to enable this! Our team can also help evaluate if switching to Vrbo would be the right choice for your market. 

Once enabled, this feature is available under "All Customizations" as seen in the below screenshot.![image](https://help.pricelabs.co/galleryDocuments/edbsn3442e25cb108ba2e801d0daf6803674b22ea8e43b48e0bc01742a293931420874a802fca0af51656ee16c1641f5ccbf9?inline=true)

## Video 

​
