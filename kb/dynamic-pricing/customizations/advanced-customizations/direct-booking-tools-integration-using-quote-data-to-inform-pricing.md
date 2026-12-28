---
title: "Quote Clicks Data and Search Demand Based Pricing"
permalink: "direct-booking-tools-integration-using-quote-data-to-inform-pricing"
article_id: "388498000567973305"
source: "https://help.pricelabs.co/portal/en/kb/articles/direct-booking-tools-integration-using-quote-data-to-inform-pricing"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-09-17"
created: "2026-08-13"
---

# Quote Clicks Data and Search Demand Based Pricing

If you use **Direct Booking Tools (DBT)** with PriceLabs, you can use quote pickup data from your direct booking website to better understand booking interest and, when enabled, allow those signals to influence your pricing. For information on how to connect your Direct Booking Tools account with PriceLabs, refer to [**Direct Booking Tools Integration**](https://help.pricelabs.co/portal/en/kb/articles/direct-booking-tools-integration-viewing-price-quote-data-in-pricelabs).

PriceLabs uses quote data, or the number of quotes generated for a property based on a given arrival date, to give you additional insight into demand for your properties. This data can be viewed alongside your existing pricing and market data, helping you understand how much interest your listings are receiving before a booking is made.

## Viewing Quote Click Data in PriceLabs
Once your Direct Booking Tools integration is active and quote data is available for your listings, you can view it in several areas of PriceLabs:

1. Listing Neighborhood Data

2. Pricing Calendar

3. Multi Calendar

In **Listing Neighborhood Data**, quote data shows you how much booking interest each property is receiving for each date. You can view these signals alongside your current rates and hyper-local market occupancy and pricing trends, giving you additional context when evaluating your pricing strategy.
![image](https://help.pricelabs.co/galleryDocuments/edbsn70f6a3b5635d2d056af2cb0a0c11e27d85988e492c418fac48968e42cbcb35baf3ebddd8247d067e1588655f5f9fa440?inline=true)
In the **Pricing Calendar** and **Multi Calendar**, you can also use calendar colors to get an at-a-glance view of quote trends. This makes it easier to identify dates or properties receiving higher or lower levels of booking interest, particularly when reviewing multiple properties in the Multi Calendar.
![image](https://help.pricelabs.co/galleryDocuments/edbsnea9beb079ae14abc0ef8036b9b6487e1fb0bf6e99851a24ceb5e59be63c142d50e35f434188d1cc20ac7df76f14d1ea5?inline=true)![image](https://help.pricelabs.co/galleryDocuments/edbsnea9beb079ae14abc0ef8036b9b6487e18513693e63da142d2661d733519b058d367a3096637acdbdcc4f9352ac5c082d?inline=true)

## Using Search Demand Based Pricing
Quote data can also be used as a pricing signal through the Direct Booking Tools integration. Accounts with DBT search data integration have a toggle in the [**Control Panel**](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel) that allows quote pickup signals from the direct booking site to automatically influence pricing.
 ![image](https://help.pricelabs.co/galleryDocuments/edbsn70f6a3b5635d2d056af2cb0a0c11e27d92eb5d8afb9648abbe2f97abd8e4afbfe25c51130cb59812e4eb7043fffc2ea8?inline=true)

When enabled, quote activity becomes more than an informational data point—it can be incorporated into the pricing engine to help make automated pricing adjustments based on booking interest. Head over to:

1. Head over to the [**Pricing Dashboard**](https://app.pricelabs.co/pricing) and click **Review Prices** on the listing.

2. Navigate to Customizations (Edit) → All Customizations.

3. Click **Search Demand Based Pricing**.

4. And, toggle the switch for Apply Using Search Demand Based Pricing.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1aa4a57e14524b1bddc0cd6ca3c05ca3dff96d62d1898904e73ec6544c61b2825a0c5322a98d7756b1fa7be0548f7949?inline=true)

This gives you a way to act on direct booking search behavior rather than simply monitoring it. For example, increased quote activity can provide an additional indication of growing interest in a property or date, while lower quote activity can provide additional context when evaluating demand.

The quote pickup pricing signal is off by default, so your pricing will not be affected unless you choose to enable it.

## What Happens If the DBT Integration Becomes Inactive?

If your Direct Booking Tools integration becomes inactive after the quote pickup pricing signal has been enabled, PriceLabs will not automatically turn the setting off. Instead, an error will appear in the Customizations panel prompting you to either restore the DBT integration or manually turn off the quote pickup pricing signal.

This ensures that you remain in control of whether the pricing signal is enabled while also making it clear when the underlying data connection needs attention.
