---
title: "Portfolio Analytics: Pacing Reports"
permalink: "portfolio-analytics-14-12-2023"
article_id: "388498000175983335"
source: "https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-14-12-2023"
category: "portfolio-analytics/pacing-reports"
updated: "2026-09-17"
created: "2023-12-14"
tags: "pacing reports, booking curve, compare against market, portfolio analytics"
---

# Portfolio Analytics: Pacing Reports

1. This report is more future-focused to bring out actionable information to drive changes in revenue management strategies and is good to be reviewed periodically.

2. The Pacing chart in Portfolio Analytics gives insights into your booking rate against a benchmark, like last year or the market. You can gauge whether your portfolio is lagging or in line with previous trends. This tool also shows last year's final market occupancy rate, indicating the proportion of market inventory sold.

3. We have updated the existing interface in the Pacing chart. Filters are now more visible to easily view the data from the past month, 3 months, 6 months, or 1 year. You can also choose to aggregate this data on a daily, weekly, or monthly basis, depending on your requirements.

4. Also, the filter selections you make will be saved for when you revisit the page. We have added a **Remember Selection** checkbox at the top right which will make sure that the selections will be saved when you revisit the page later. 

5. **Airbnb Fee Structure Change Impact:** Since Airbnb commission are going to be included within the nightly rate starting September 15, 2026, we are adjusting both historical bookings and prices to include Airbnb commission at the time. This change is important because YOY listed price, ADR, revenue and RevPAR comparison of future months (where Airbnb commission is included in nightly rates) with past bookings (where Airbnb commission was separately added to nightly rates) would not be fair. Without this change, it would look like the market ADRs have grown while in reality they have only adjusted to incorporate Airbnb commission. Do note that other fixed fees (like cleaning fee, linen fee, etc.) will continue to be excluded.

## Pacing
This report is one of the coolest parts of the Portfolio Analytics dashboard - you can look at your listed rates, as well as  occupancy, ADR, and RevPAR, for future dates but also overlay it with the same data from a Market Dashboard to easily identify where your prices stand against the market, and how your occupancy relates to the market! It shows more "**current state**" compared to what happened at the same time last year.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1a13b20907fba1968bd82bf4f7fb3b6f4e3962de98f91024696cafdf8d4e70e3e53eb7713569a12d760ea6f63dafe914?inline=true)

Even if you don't compare against market data, this can help you easily spot dates that are under/overperforming and may need any pricing adjustments (if you use portfolio occupancy rules in PriceLabs, those should already be accounting for it!).
### **Pacing against yourself:**

This gives you forward-looking listing rates, occupancy, ADR (booked), and RevPAR.For occupancy, ADR (booked), and RevPAR, we also compare them to the same day last year to help understand how things are.

Check the 'Final last year' box to review and compare the final metrics for last year. 
![image](https://help.pricelabs.co/galleryDocuments/edbsn7de2917997f98767bcb1471d5d70d5dbf434b968eedc1da3f568c97ab9ca23c39813e657987d66eb864552ec9a986919?inline=true)

### **Pacing against the market:**

You can **add market info from the top right menu** that overlays on the listed price and occupancy chart. This would make the graphs look much more busy than before, but if given time to understand, the data can prove very powerful.

Please note that this is only possible if you also have an existing [**Market Dashboard**](https://help.pricelabs.co/portal/en/kb/articles/market-intel-dashboard) subscription.
As seen below, it lets you compare your listing metrics vs the market metrics in three different formats:

1. Your occupancy/ADR/RevPAR vs market occupancy/ADR/RevPAR (the gray and red solid lines)

2. Your occupancy/ADR/RevPAR **last year today** vs market occupancy/ADR/RevPAR **last year today** (the gray dotted and red dotted lines)

3. Your occupancy/ADR/RevPAR **last year final **(the semi-dotted gray line)
![image](https://help.pricelabs.co/galleryDocuments/edbsn7edadc11dce32453f15a19ef6b37dcf0f0227f8599f8ecde8ea030bb8107731505cf778d963422576bd261aec46a852c?inline=true)

These charts can also be aggregated to monthly/weekly/daily views. It also lets you easily download a listing-level report or date-level insights (including market data)!
![image](https://help.pricelabs.co/galleryDocuments/edbsnf16819b9f743415c137bba91253c705a6a5417d6c1a4a9a7962dda5bd6b9822b99be4dbb63f3ec2b56cc312c14dc8dca?inline=true)

## Booking Curves

![image](https://help.pricelabs.co/galleryDocuments/edbsn8bb73ec16748306842d7f5f8a1dce066e5fbb0e1aba58ed599a57d37e67a1989bed143f7bf35e8bf3e0cef98869ad38c?inline=true)

This report shows the "evolution" of how your listings are performing in the current state. By default, it includes some current months showing how the revenue, occupancy, ADR, and RevPAR have been building up for upcoming months. 
### Setting Date Range and Compset

1. You can add a custom date range like in the screenshot below, which shows multiple months.
![image](https://help.pricelabs.co/galleryDocuments/edbsn59d88c8eb49d532359d66f23f662480204758931df651256418b21163f56613307e07b92feab5c7f75156a32ffd860b4?inline=true)
2. If you'd like to do a year-over-year analysis, you can choose the Custom option.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4ad58c405689954495cb51f5132d808eddb7c286a295c886a36f5f420673e20ad095b83d058e52ba9d42f485664fc800?inline=true)

3. If you'd like to compare your listing's pacing to a your Market Dashboard, you can also select your compset. This allows you to directly compare your portfolio's booking curves against market trends for any given month. Please note: when "Market" comparison mode is active, downloaded CSVs will now include market-specific columns and clearly indicate that the data represents market trends.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0ebafc668b0efa7651f41fc38a5435ea4efa4da7a16040297027f06d596041da974153d1c837c4128eb03fd4e8452010?inline=true)

## Additional Information

1. Reservations are fetched from PMS and channels once daily; thus, the Portfolio Analytics data refreshes every 24 hours.

2. Pro tip: Click on the legends to the bottom of each chart to **enable/disable** them and gradually add data as you're more comfortable reading it
![image](https://help.pricelabs.co/galleryDocuments/edbsnccf9ffd84608c45019f53d63acac7d4285631dc8ad07f8e9b691fa1d10f243176fccc500a19ea7fd14a50410332ba4ac?inline=true)

Read more about how you can [**make the most of data visualizations in PriceLabs.**](https://help.pricelabs.co/portal/en/kb/articles/making-the-most-of-the-data-visualizations-in-pricelabs)

You can also check for examples the uses of Pacing Report here: [**Mastering Portfolio Analytics: Using Pacing Reports to Track and Adapt (A Compilation of Case Uses)**](https://help.pricelabs.co/portal/en/kb/articles/mastering-portfolio-analytics-using-pacing-reports-to-track-and-adapt#Comprehensive_Explanation_on_Listed_Price_Occupancy_ADR_and_RevPAR)
We hope you will find this new page a valuable resource - do let us know if you have any feedback on how these can be improved!
