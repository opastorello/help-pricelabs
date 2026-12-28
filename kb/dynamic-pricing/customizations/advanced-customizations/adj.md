---
title: "Adjacent NIght Factor"
permalink: "adj"
article_id: "388498000011144922"
source: "https://help.pricelabs.co/portal/en/kb/articles/adj"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-11-29"
created: "2020-05-04"
tags: "adjacent factor, after reservation, adjacent, customziation"
---

# Adjacent NIght Factor

The **Adjacent Night Factor** customization allows users to adjust prices for the days **before and after a booking**, helping to either **encourage or discourage** back-to-back reservations. This feature is useful for managing **gaps between bookings** and optimizing revenue based on operational needs.

## **Before You Start**

1. Can be applied within a range of **1 to 30 days**.

2. Adjusted rates take effect **after the next sync**, which happens automatically overnight. If you want to sync the new prices immediately, click **Save & Refresh** and **Sync Now**.

3. By default, **Adjacent Night Factor does not apply to weekends**, but you can enable **Also apply on weekends** manually.

4. Please note that, depending of your current plan, Adjacent Night Factor may not be immediately available in your customization. If you do not see this on your listing's customization, please follow this guide to: **[Toggling a Feature ON](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel)**

## **Benefits of Adjacent **Night **Factor**

- Helps **prevent unbooked gaps** between reservations by applying a discount.

- Can be combined with **Orphan Day and Last-Minute pricing rules** for advanced pricing control.

- Allows users to **increase rates to discourage same-day turnovers**, which can be useful for large properties with higher cleaning costs.
  - Please note that for most PMS/OTAs, you can prevent same-day turnovers using a setting usually called **Preparation Time** or **Turnover Bugger**. We recommend you **set this directly in the PMS/OTA** and only use Adjacent Night Factor to discourage same-day turnovers if the feature is unavailable in the PMS/OTA.

## PriceLabs Recommended Option

Adjacent Factor can be set to **Custom** or **PriceLabs Recommended**. PriceLabs Recommended is a ready-made discount for hard-to-sell nights next to a booking. Most guests want more than one night, so these nights tend to stay empty. You don't need to build any rules.

- Applies a flat **5% discount** to an unbooked night directly **before or after a booked night** (one night on each side).
- **Weekends are skipped by default**, based on your own weekend definition. Tick the weekend checkbox to include them.
- **Dates more than 180 days out are skipped.**
- **Dates with a min stay of 7+ nights are skipped**, which covers Sat to Sat style booking patterns.
- **Holidays:** Adjacent holiday dates get the discount only when the listing's holiday period is **at least 50% booked**. The weekend checkbox applies here too.
- The **price tooltip** in the Pricing Calendar shows when the adjacent discount is applied, and a short explainer sits next to the option in Customizations.

**Example 1:**

- Booking: Tue to Thu
- Open nights: Mon and Thu (weekdays)
- **Applied Discount: 5% on both nights**

**Example 2:**

- Open Mon night next to a booking
- Last-Minute Discount: 15%
- **Applied Discount: 15% (Last-Minute Discount only)**

**Example 3:**

- Booking: Sun to Wed
- Open night: Sat, weekend checkbox off
- **Applied Discount: None**

## **Steps to Apply Adjacent **Night **Factor**

1. On the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click **Review Prices** on the desired listing, then click **Edit** under Customizations.

2. Under the **All Customizations** tab, select **Adjacent Night Factor** and turn on the toggle.
3. On the dropdown, choose whether to apply** PriceLabs Recommended**,** Fixed **or **Percent Adjustment.
**
4. If you selected Fixed or Percent Adjustment, enter the **desired adjustment percentage, **specify if this is a **discount **or **premium, **and **how many days before or after a booking** the adjustment should apply.

5. (Optional) Tick **"Also apply on weekends"** if you want this customization to affect weekend pricing.

6. **Save changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn11a36fbd67ed785d10378aca42207ece6a2df25595dab874f1043a8cc8b8bc1ad48698dab0e856b3a94b40e9ef84e1f6?inline=true)

## **How Adjacent **Night **Factor Interacts with Other Discounts/Premiums**

When combined with **Orphan Day or Last-Minute pricing**, PriceLabs follows these rules:

- **If multiple discounts apply**, the **largest discount** is used.

- **If multiple premiums apply**, all premiums are stacked together.

- **If a mix of discounts and premiums apply**, the system applies:

  - The **largest discount** + the premium.

  - If there is **one discount and two premiums**, both premiums apply.

**Examples**

**Example 1:**

- **Orphan Discount:** 40%

- **Last-Minute Discount:** 30%

- **Adjacent Night Factor Discount:** 20%

- **Applied Discount:** **40% (Orphan Discount)**

**Example 2:**

- **Orphan Discount:** 40%

- **Last-Minute Discount:** 30%

- **Adjacent Night Factor Premium:** 20%

- **Applied Adjustments:** **40% discount (Orphan) + 20% premium (Adjacent Night Factor)**

**Example 3:**

- **Orphan Premium:** 40%

- **Last-Minute Premium:** 30%

- **Adjacent Night Factor Discount:** 20%

- **Applied Adjustments:** **All three apply (Orphan 40% premium, Last-Minute 30% premium, Adjacent Night  Factor 20% discount).**

## **Additional Notes**

- Rates will **only adjust after a sync**—if a booking happens early in the day, the **Adjacent Night Factor will apply during the next automatic sync** or immediately if a **manual sync** is triggered.

- Adding a **premium** makes adjacent days less attractive, but it **does not guarantee** that they won’t be booked.

- The **listing's maximum price still applies**.

## **Video 
**
