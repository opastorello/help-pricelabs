---
title: "Preventing Gap Creation Using Minimum Stay Settings"
permalink: "preventing-gaps"
article_id: "388498000084134239"
source: "https://help.pricelabs.co/portal/en/kb/articles/preventing-gaps"
category: "dynamic-pricing/pricing-strategies"
updated: "2026-12-15"
created: "2022-08-17"
tags: "minstay, adjacent after, prevent gap, adjacent, minimum stays, prevent orphan gaps, orphan gap"
---

# Preventing Gap Creation Using Minimum Stay Settings

The latest updates allow all PriceLabs users to prevent orphan gaps from appearing in their calendars by using minimum stay setting for **adjacent days after an unavailable night.**
## Before You Start

1. Consider Check-in/Check-out Restrictions

2. If your PMS or channel manager supports check-in/check-out restrictions, you may benefit from using PriceLabs’ Smart Check-in and Check-out feature. This can help manage availability gaps even more smoothly.

3. Learn more about [Smart Check-in/Check-out ](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature#Smart_Check-InOut_Settings)here

4. The feature **allow minstay increase** is only available by request. Reach out to our support team at [support@pricelabs.co](mailto:support@pricelabs.co) and request that the feature be enabled on your account. Once this feature is enabled, you'll need check the 'allow minstay increase' box in your minimum stay settings.

## Setting your minimum stay to discourage or prevent orphan gaps from being created in your calendar

As mentioned, you'll need to use rules for 'Adjacent days after unavailable nights'. Let's say your default minimum stay is 3-nights, then start by setting a minimum stay for the first night after a booking as 3-nights. This ensures that guests must stay for at least 3 nights if it's a back-to-back reservation.

To access the 'Adjacent days after unavailable nights' minimum stay setting, just click the 'More Advanced options' at the bottom right corner of the Minimum Stay Settings.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc1f1110672d1e9446b5fba71933f83ad06385b00773bef92d3fc5cbb0e23373ad482e1aac32b461e4353112740c1aae9?inline=true)

Next, set a minimum stay of 7-nights for the second night after the booking. This will discourage new reservations starting that day, unless they are for at least 7 nights (Screenshot).![image](https://help.pricelabs.co/galleryDocuments/edbsne76faca10a841da71c1f0f95f1d78e354d272321565f280f82df4928c643165a37f51b197f2972dfc5ea725ec2de90dc?inline=true)

However, if your goal is to completely avoid 1-night gaps, you can set a higher value, such as a '99' nights minimum (Screenshot 2).![image](https://help.pricelabs.co/galleryDocuments/edbsnbe8232cce1569a3958fe78922f21e172b55be758943b01eaef2ed233541410c486290073fafdde7228177f7874438026?inline=true)

If you'd also like to prevent 2-night gaps on your calendar, you can just apply the 7 (or 99)-night minimum 'within 3 nights after an unavailable night' (screenshot 3).![image](https://help.pricelabs.co/galleryDocuments/edbsn2896d0b2994e936a668266474d8b5fcb5c619e802ee19ae7624f41ac9d2cf4274631bb1f6dcff657e808099e74806b65?inline=true)

By implementing this rule, if a new reservation is booked starting on day 4, you will have a 3-night gap between reservations. While still not ideal, this gap may be easier to fill than a 1 or 2-night gap.

Overall, these rules will help you to maximize your occupancy rate and minimize any gaps in your calendar. 

It's important to note that the minimum stay rules for orphan gaps have a higher priority than the minimum stay rules for adjacent days. This means that if a conflict arises between the two rules, the minimum stay rules for orphan gaps will take precedence.
To better understand the hierarchy between all the minimum stay rules, you can [click ](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy)here to view a detailed list.
