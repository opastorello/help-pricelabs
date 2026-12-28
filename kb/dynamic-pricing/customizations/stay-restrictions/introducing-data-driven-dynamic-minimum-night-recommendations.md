---
title: "How the Minimum Stay Recommendation Engine Works"
permalink: "introducing-data-driven-dynamic-minimum-night-recommendations"
article_id: "388498000073738605"
source: "https://help.pricelabs.co/portal/en/kb/articles/introducing-data-driven-dynamic-minimum-night-recommendations"
category: "dynamic-pricing/customizations/stay-restrictions"
updated: "2026-12-15"
created: "2022-06-03"
tags: "stay restrictions, min los, minimum night setttings, min-stay, min-nights, min stay"
---

# How the Minimum Stay Recommendation Engine Works

Back in 2017, we introduced our dynamic minimum stay settings, and it was an instant hit! The ability to reduce minimum stay settings by lead time and automatically open up gap nights was an additional revenue lever that naturally should have been part of a revenue management system, and we were happy to have led the charge there! In Feb 2022, we rolled out our enhancements to those settings, with capabilities for more layers, adjacent night settings, and the possibility of setting these differently by season!

One piece of feedback we heard from customers often - it's not always easy to figure out what those settings should look like. What should your far out minimum stay be? How much should they change by lead time? What if you want to focus more on mid-term rentals? Our data science team has been working on answering this question since last year, and we have something exciting to share! But before we go into how we come up with minimum stay recommendations, it is important to understand what minimum stay settings help with.

## **Why use Dynamic M**inimum S**tay Settings**
Minimum Stay Restrictions are one of the key controls you have to create rules to decide which reservations you're okay taking, and which ones you're not fine with. There are two primary reasons to use dynamic minimum stay settings:
1. **Operational: **The easiest example of this is one night stays on weekends usually signal a party, which most short-term rentals want to avoid.
2. **Revenue maximization:**

  1. If you set your minimum stay *too low*, you might get many short bookings far out. Taking a short booking precludes you from being able to take longer bookings on the days around it. So even though you got "*guaranteed revenue"* from the days that got booked, the dates around it now have a smaller chance of booking.

  2. If you set your minimum stay *too high*, you might be able to protect your calendar to get long bookings, but any unsold days will see lesser demand, or if there are gaps shorter than minimum stay setting, none at all.

Our dynamic minimum stay settings allow you to have your minimum stay settings change by lead time, gap length, adjacent days and more! With this new update, we are able to also recommend what those settings might be to maximize revenue! But before we get there, let's look at the operational aspects of this.

## **Your operational preferences are why our recommendations are editable**

While we do know a lot about revenue maximization and booking patterns in your market, we don't know everything about your operations and preferences. Our methodology focuses on revenue maximization, and we make our recommendations editable so you can change or skip certain settings that don't work well with your operations!

For example, in the suggestions below you are able to uncheck the "last minute" setting that was lowering minimum stay to 1 night within last 6 days. Note that you may still get a 1 night booking when there's a gap - if you don't want those either, you can edit the orphan night setting after clicking "**Apply and Customize**" as well!![image](https://help.pricelabs.co/galleryDocuments/edbsn41f3f38a23fe1454a9772c9cd7d7d9dd350bbaca9973a86b42d0a78843d5324d4bfdf12395c29eb474b0f543492fd4c2?inline=true)

Our recommendations can be edited before you apply to a listing. You can check our full guide on [**minimum stays**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights) for more details.

When our tool picks up a different minimum stay for seasonal months, you can click on the info button to see our recommended minimum stays for those months, you can read more about it below on Seasonal adjustments.
## **The methodology: "opportunity cost" vs "guaranteed revenue"**

At the core of our minimum stay recommendation engine is "*opportunity cost*". In simple terms, selling a couple of nights 11 months out brings some "*guaranteed revenue*" (the revenue from those two nights). This feels great, and barring a cancellation, you are now guaranteed certain income for that month. However, for the dates surrounding the two nights that got booked, the chances of getting booked reduces pretty drastically. That drop in potential revenue from nights around the booked dates is the "*opportunity cost*".

To illustrate this, consider the example below showing a calendar with 10 days and 2 nights (15th and 16th of the month) booked with a 2 nights stay.![image](https://t3381668.p.clickup-attachments.com/t3381668/978e2a24-05d2-43da-a342-a11deb95e894/image.png)

Now let's focus on the previous night (the 14th) and as an example, overlay the possible 4 night reservations that could book the 14th night:![image](https://t3381668.p.clickup-attachments.com/t3381668/1abb0392-a9c6-49c0-9273-ec200e63fac4/image.png)

Because the 15th isn't available, the last 3 of those potential bookings aren't really possible anymore.![image](https://t3381668.p.clickup-attachments.com/t3381668/e52ac3a4-b807-4de6-8e71-e0708f820411/image.png)

Once the 2 nights (15th & 16th) are booked, it's not just the 14th that experiences a drop in potential demand, but also other nights around it. For example, a lot of week long stays that would have previously booked the 11th will now not be able to.
The question remains - how many of these longer bookings that could potentially bring larger revenue (by also booking the 14th and other adjacent nights) do we forecast in the market?

- If not many longer bookings are expected, the opportunity cost is low and we should take the guaranteed revenue from that short booking.
- If a lot of longer bookings are expected, maybe, the opportunity cost might be high enough to where there's a benefit to holding out with a longer minimum stay requirement and not take that guaranteed revenue!

The example above illustrates that one part of calculating the "*guaranteed revenue" vs "opportunity cost*" tradeoff is easy:

1. Everyone knows the ***guaranteed revenue*** if you were to get that short booking.

2. Estimating ***opportunity cost** *is trickier. Our data science team has been working on this since last year, and we've come up with a nifty way to incorporate local demand patterns and booking probabilities into an optimization framework to find that tipping point where taking a shorter booking will be worse for the overall listing revenue. That tipping point becomes your minimum stay recommendation.

With the above examples and context, you'll notice a few things about our minimum stay recommendations:

1. They tend to suggest having longer minimum stay  requirements far out. Generally speaking, a lot of demand is yet to book, and you'll still have a pretty good chance of booking those nights later on even if you turn down demand for shorter stays.
2. As a date gets closer (e.g., last minute), we'll generally recommend reducing the minimum stay restrictions to take those shorter bookings. When there's relatively little demand left to book, it's better to take that "assured revenue" from that short booking instead of holding out for "potential revenue" from longer bookings that might not materialize.
3. In markets where a lot of longer bookings do happen last minute, you will see that the last minute recommendations might not drop down as much. This is because the recommendations look at the localized booking patterns of similar properties in the area (more on that below)!
4. In markets with low overall demand, the recommendations would tend towards lower minimum stay restrictions (take whatever bookings you can get).

5. High demand months might be recommended in the seasonal suggestions for increasing minimum stay.

## **The demand data feeding our methodology**

If you've been using our [**Market Dashboards**](https://hello.pricelabs.co/market-dashboards/) in the last couple of years, you've probably already seen the kind of detailed booking pattern analysis that we have built over the years for markets around the world.
When running the minimum stay recommendation algorithm for any listing, we look at demand patterns by length of stay and booking window for various seasons for similar properties around your listing to suggest the min-night settings for your listings!

**Two modes: short-term vs mid-term rentals**
Many of our customers (especially in urban locations) do see a significantly higher proportion of mid-term bookings on their properties. We created these two modes based on observations that many customers prefer one over the other for operational reasons.
- If you select "**Prefer short-term**", we'll remove the 15+ night bookings from the market demand (and related supply) and show recommendations
- If you select "**Prefer mid-term**", we'll consider all the demand in the market. Note that even with all the demand included, if there's not enough mid-term demand out there, the recommendations might still allowing short stays. Mid-term suggestions incorporate demand for stays longer than 14 nights, but if such demand isn't enough, the recommendations might still be lower.

## PriceLabs Recommended Minimum Stay Setting
This is an option you can set in in your Minimum Stay Settings. PriceLabs automatically applies the recommended minimum stay requirement. You simply need to enter a Lowest Minimum Stay and a Highest Minimum Stay (optional). If PriceLabs Recommended is selected, the recommendations auto-refreshes every month.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec2a298dbc82ba0692372a8ee8270e6535266d6f5d2f183d92b415ac80526c9c86827de906262c3ef9639bf850b99ed0?inline=true)
There are three options:

1. PriceLabs Recommended (Short-Term Rental

2. PriceLabs Recommended (Mid-Term Rental)

3. PriceLabs Recommended (Multi-Unit Rental)

**Lowest Minimum Stay and a Highest Minimum Stay**

1. Lowest Minimum Stay - your lowest minimum stay to make sure our recommendations don't go below the shortest number of days you allow.
2. Highest Minimum Stay - your highest minimum stay to make sure our recommendations don't go above the most number of days you are willing to accept.

**Review Recommended Stay Settings**
This feature allows you to view the monthly recommended minimum stay setting.

**Adaptive Occupancy Adjustment**
If your listing's occupancy for the next 90 days is below the market, We'll reduce the minimum stay:

1. By 1 night if it's 10-20% lower than the market
2. By 2 nights if it's more than 20% lower than the market

For example, if your market driven minimum stay recommendation is 3 nights and your occupancy is 10% lower than the market, your minimum stay required would be 2 nights.
**Important notes**

1. The minimum stay will not go below the lowest minimum stay allowed

2. This is only seen on tooltip, and in the summary we just show our recommended number
![image](https://help.pricelabs.co/galleryDocuments/edbsn8e08cb73fb911e8a78e656caaf4117cd270788c34bcf97308bc7026c7fed95d4c58b58ea20330a7abbbd08ff9e327302?inline=true)

## **Seasonal adjustments**

For very seasonal markets (like the ski market above, or many beach markets), our annual recommendations might not be the right fit for all the varying demand patterns. To account for this, we also run the opportunity cost optimization for each months' demand in isolation to see if for a given month, the recommendations deviate from the overall recommendations.
These "exception" months are called out with our recommendations, and you can easily create special requirements for these using our recently released [**seasonal profiles**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights#Saved_profiles_for_minimum_stay_restrictions). As an example, for the recommendations for a market where December is low season, you might see that we recommend decreasing the minimum stay for December.
![image](https://help.pricelabs.co/galleryDocuments/edbsnaa0d773c71bdf03464d058d768e8dd3d2663ae7cf7aa4a48c7a03808e3095fee363767bc4c2dd2ebd47969b0725e7cca?inline=true) 
And you can use these recommendations to create your minimum stay profiles and apply them to your seasonal profiles. For more details on this process, you can check our guide [**here**](https://help.pricelabs.co/portal/en/kb/articles/creating-and-using-min-stay-profiles).

## **How frequently should you update these settings**

Though the data we gather updates daily, the recommendations don't change as often (the long term booking patterns don't change as frequently). You don't have to check the recommendations more than once a month - if your property is under-performing the market, it might be helpful to edit the minimum stay recommendations and lower them to boost the performance and gain reviews that can help long term.

As always, please reach out to our support team with feedback, thoughts and suggestions on this at [**support@pricelabs.co**](mailto:support@pricelabs.co)!
