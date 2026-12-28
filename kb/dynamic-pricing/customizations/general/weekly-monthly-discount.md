---
title: "Weekly and Monthly Discounts"
permalink: "weekly-monthly-discount"
article_id: "388498000114380586"
source: "https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount"
category: "dynamic-pricing/customizations/general"
updated: "2026-08-14"
created: "2023-02-27"
tags: "monthly, weekly discount, discount, monthly discount, weekly"
---

# Weekly and Monthly Discounts

Weekly and monthly discounts are pricing strategies designed to encourage guests to book longer stays—typically a full week or month. These discounts attract guests looking for extended stays by providing a cost-saving incentive.

As a revenue management tool, PriceLabs allows you to consolidate your discounting into one platform. When set in PriceLabs, these discounts are transmitted to your PMS when generating a booking quote for stays that meet the required duration.

## Before You Start

1. The **Weekly and Monthly Discounts** customizations are currently only available with select integrations. Check the [list of supported integrations below.
](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount#Monthly_Discount_-_Feature_Availability:~:text=While%20we%20aim%20for%20universal%20support%2C%20this%20feature%20is%20currently%20available%20for%20the%20following%20PMS%20integrations)
2. The number of days in a *month* varies across PMSs based on how they define a "monthly" stay. For example,
  1. Bookerville considers 30 nights as monthly,
  2. VRBO uses 28 nights.
  3. There are other PMSs like Guesty and Hostify where we are asked to send a "monthly" price directly. The PMS itself handles the logic and can configure what qualifies as a monthly stay (28, 30 nights, or more).

## **How Do These Discounts Work?**

For example, if a **20% monthly discount** is set in PriceLabs, the system will send the usual daily rates to your connected platform. If a booking meets or exceeds 30 days, a **20% discount** will automatically apply to the total booking amount.

**Important:** Average daily rates **can be lower than your set minimum price** due to weekly/monthly discounts. These discounts apply **on top of PriceLabs’ recommended rates**.

Each PMS or Channel Manager handles weekly and monthly discounts differently.

## **Weekly and Monthly Discount - Feature Availability
**
While we aim for universal support, this feature is currently available for the following PMS integrations:

| PMS | Weekly discount | Monthly discount |
|---|---|---|
| 365Villas | Yes - must be set in PriceLabs | Yes - must be set in PriceLabs |
| Bookerville | Yes | Yes |
| BookingSync | Yes | Yes |
| Guesty** | Yes - but not supported in Guesty lite | Yes - but not supported in Guesty lite |
| Hostex | Yes | Yes |
| Hosthub(Syncbnb) | Yes | Yes |
| Hostify | Yes | Yes |
| LosjiTech | Yes | Yes |
| MyVR | Yes | Yes |
| RentalWise | Yes | Yes |
| Rentals United | Yes - must be set in PriceLabs | Yes - must be set in PriceLabs |
| Suches Vacations | Yes | Yes |
| Tokeet | Yes | Yes |
| VRBO | Yes | Yes |
| URBooked | Yes | Yes |

*The details in the table above may change at any time as we continue expanding support for more PMSs. If your PMS is missing or if you need confirmation, please reach out to [support@pricelabs.co](mailto:support@pricelabs.co).** Guesty and Guesty for Hosts are different integrations. In this case, "Guesty" refers to Guesty for Pros.
## **How to Set Up Weekly/Monthly Discounts in PriceLabs
**

1. On the **[Pricing Dashboard](https://pricelabs.co/pricing)**, click **Review Prices** for the listing you want to set up.

2. Click **Edit** on the **Customizations** panel.

3. Click **All Customizations** and select **Weekly Discounts** and/or **Monthly Discounts**.

4. Enable the toggle for **Weekly Discounts** and/or **Monthly Discounts**, then set your preferred value.

5. Click **Save Changes**, then click **Sync Now** to apply the changes immediately. If not, the changes will be pushed during the next scheduled sync.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8352bc74683f3db0f9af3990ea054b638bacd656acf8ee8aa0fefd85fd27861ee0e8644acfb3b82c2a04d801182c2adc?inline=true)

### ****Reminder:****

1. No default values are set for these discounts.
2. Discount percentages range from **0 to 75%**.
3. You **do not need to add a negative sign (-)**; the function automatically applies the discount.
4. Discounts apply on top of daily rates, so the final price **can be lower than the minimum price**.

## **Setting Up Weekly/Monthly Discounts on PMS with Length of Stay (LOS) Pricing
**

Some PMSs support **Length of Stay (LOS) Pricing Adjustments**. If your PMS supports LOS pricing, you **must configure weekly/monthly discounts using LOS settings** in your PMS.

For details, refer to our [**Length of Stay Pricing Adjustments**.](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing)

## **FAQs**

1. **What is the difference between "Yes" and "Yes - must be set in PriceLabs"?**

  1. If a PMS has **"Yes - must be set in PriceLabs,"** you **must** set up the discounts in PriceLabs. Otherwise, PriceLabs will overwrite any values you set directly in your PMS.

2. **What if my PMS or OTA is not listed?
**
  1. If your PMS or OTA is **not listed**, you need to configure the discounts directly in your **PMS or listing channel**.

>

## **Video**
