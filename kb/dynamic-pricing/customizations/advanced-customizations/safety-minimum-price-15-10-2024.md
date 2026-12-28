---
title: "Safety Minimum Price"
permalink: "safety-minimum-price-15-10-2024"
article_id: "388498000263749388"
source: "https://help.pricelabs.co/portal/en/kb/articles/safety-minimum-price-15-10-2024"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-06-16"
created: "2024-10-16"
---

# Safety Minimum Price

## Before You Start
Safety Minimum Price is enabled by default is some accounts. However, it may still need to be enabled for older accounts. In this case, please reach out to [support@pricelabs.co](mailto:support@pricelabs.co) so we can enable it for you.
## What is Safety Minimum Price (SMP)?

The Safety Minimum Price (SMP) is a feature designed to ensure that your minimum nightly rate never drops below a certain threshold. This threshold is based on your historical booking data, specifically the Average Daily Rate (ADR) you received last year for similar stay dates. It helps prevent underpricing, especially for bookings far in advance, by automatically setting a safety net for your minimum prices.

## Why Use Safety Minimum Price (SMP)?

Many users may unintentionally underprice their listings due to incorrect settings or market conditions, which can lead to lower-than-expected bookings. For example, if your property was booked at $500 per night last year in July but you accidentally set a low base price this year, you could get bookings at $300 per night. This situation can cause disappointment, especially when preventable. SMP safeguards you by ensuring your minimum price is in line with what you’ve successfully charged in the past.

## Calculating Safety Minimum Price

To calculate the Safety Minimum Price, PriceLabs uses historical data and adjusts for market fluctuations. Here’s how we determine the SMP for each date:
1. We take same day of week for last year data.

2. By default we consider the weighted average for a 3-week range to normalize impact and negate impact of random events.

3. For events & holidays identified by PriceLabs, we take the maximum of a 3-week range.

4. If the calculated SMP is lower than your set minimum price, the SMP won't be applied for that date. Instead, your minimum price will take precedence. This ensures that your property will never be priced below the threshold you've set, protecting your rates from underpricing while maintaining flexibility.

### Non-holiday and Non-repeating Holiday Dates
Imagine you want to calculate what your SMP will be for Aug 15, 2025 (Friday). Following are step by step process to calculate the same -

1. Find Same Time Last Year (STLY) date for Aug 15, 2025 (Friday). This will be Aug 16, 2024, since it's the nearest Friday.

2. Find 3 adjacent same weekday dates corresponding to STLY date. This will be Aug 9, 2024 (Friday) and Aug 23, 2024 (Friday)

3. Calculate SMP using this formula

  1. SMP = 1*1 Weighted Average of (STLY, STLY - 1 Week, STLY + 1 Week)
  2. SMP (Aug 16, 2024) = 1.1* Weighted Average of (Aug 16 2024 ($50), Aug 9, 2024 ($0), Aug 23, 2024 $0)

  3. SMP (Aug 16, 2024) = 1.1 * $50 (Weighted Average) = $55

****

| Date | STLY | STLY - 1 Week | STLY + 1 Week |
|---|---|---|---|
| Aug-15-2025 | Aug-16-2024 | Aug-9-2024 | Aug-23-2024 |
| SMP = 1*1 Weighted Average of (STLY, STLY - 1 Week, STLY + 1 Week) | $50 | $0 | $0 |
| SMP (Aug 16, 2024) = 1.1* Weighted Average of (Aug 16 2024 ($50), Aug 9, 2024 ($0), Aug 23, 2024 $0) |  |  |  |
| SMP (Aug 16, 2024) = 1.1* * $50 = $55 |  |  |  |

### Repeating Holiday and Event Dates

The Logic Breakdown:**
**
1. Anchor Mapping: Instead of comparing calendar dates directly, we map the Exact Date of the holiday in the current year to the Exact Date of the holiday in the previous year.
2. Handling Date Spans: For holidays that span multiple days, we calculate the surrounding dates relative to that central Exact Date. If a date is two days prior to the holiday this year, it maps to two days prior to the holiday last year.
Imagine the exact date of the holiday this year is July 17 while that of last year is July 10. Following are step by step process to calculate the same -

1. Identify the Exact Holiday Date (Anchor Date)

  1. For holidays, we first determine the Exact Date of the holiday in both the current year and the previous year.

  2. This Exact Date acts as the anchor point for all comparisons.

  3. Example:

    1. Exact Date (Current Year): July 17, 2026

    2. Exact Date (Last Year): July 10, 2025

2. Map the Exact Date to Same Time Last Year (STLY)

  1. Once the Exact Date is identified, we map:

    1. July 17, 2026 → July 10, 2025

  2. This establishes the central reference point for STLY calculations.

3. Map Surrounding Dates Relative to the Anchor

  1. For holidays spanning multiple days, each date in the range is mapped relative to the Exact Date.

  2. If a date is:

    1. 2 days before the Exact Date this year → map it to 2 days before the Exact Date last year

    2. 1 day after the Exact Date this year → map it to 1 day after the Exact Date last year

4. STLY Mapping for the Holiday Span
| Holiday Date (Current Year) | Relative Offset | STLY Date (Previous Year) |
|---|---|---|
| July 15, 2026 | −2 Days | July 8, 2025 |
| July 16, 2026 | −1 Day | July 9, 2025 |
| July 17, 2026 | Exact Date | July 10, 2025 |
| July 18, 2026 | +1 Day | July 11, 2025 |

5. Week Range Consideration for Holidays

  1. For holidays only, we apply a fixed one-week range when calculating historical comparisons:

    1. Only STLY − 1 week, STLY, and STLY + 1 week are considered

    2. This rule applies regardless of the global 3-week or 5-week settings

## Key Benefits of Safety Minimum Price (SMP):

- **Prevents Underpricing**: Ensures your listing doesn’t get booked at a significantly lower rate than in previous years.
- **Customizable Control**: Allows you to decide when and how SMP applies to your listings.
- **Protects Far-Out Bookings**: Especially useful for long-term dates where market fluctuations may cause prices to dip unexpectedly.
- **Effortless Setup**: Easy to implement for both small hosts and large property managers, with scalable options across accounts or individual listings.

## Applying Safety Minimum Price
The Safety Minimum Price is only available for Property Management Systems (PMS) or Channel Managers which provide PriceLabs with **Nightly Revenue details for every booking/reservation**. If your PMS does not support providing us with Nightly Revenue details, then you won't be see the option of Safety Minimum Price.

### Safety Minimum Price Options

- **PriceLabs Recommended**: This setting looks at last year’s ADR for the same dates and applies it to your current rates, ensuring you don't go below the successful price points of the past.
![image](https://t3381668.p.clickup-attachments.com/t3381668/574915b7-25c6-4cdb-9f25-1c267648be7d/image.png)
  - Note the % input box in the above helps with determining the inflation impact. For example, if you want that for the coming year, you want your SMP to be 10% more than last time of what you charged your guests.

  - You might not want to keep this number very high. 110% is safe choice, you can also choose a number that is smaller like 100% or 105% (signifying no or 5% raise respectively)

- **Do Not Apply Safety Minimum Price**: SMP will not be used for your listings. The minimum price that you have set for your listing will be in effect.
![image](https://t3381668.p.clickup-attachments.com/t3381668/3b3eaf6c-c475-452b-844b-9b9fcc54a118/image.png)
- **Custom Option**: In this mode, you can customize SMP by adjusting it based on specific date ranges, holidays, or other preferences. 
![image](https://help.pricelabs.co/galleryDocuments/edbsn42e3b386a480091240fdac279c64fcaa6172abf1a812cf311e76cb1a91ced0a375d03534040563373ffb69f8af46a05b?inline=true)

### Updating Listing Level Safety Minimum Price

You can apply SMP on the listing level. To do this, just follow the steps below:

1. From the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click on the "**Review Prices**" button

2. Once on the Pricing Calendar, click the "**Edit**" button on the Customizations panel

3. Go to the **All Customizations** tab and enable the toggle for **Safety Minimum Price**

4. Configure your Safety Minimum Price and save your changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn86ed9a492d4fab2b922b6962e35603b3f947690c6f25b15a6ee2d704c4ffadcfdf4c7deff33a69428773e3554cf741a0?inline=true)

### Disabling Listing Level Safety Minimum Price

1. From the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click on the "**Review Prices**" button

2. Once on the Pricing Calendar, click the "**Edit**" button on the Customizations panel

3. Go to the **All Customizations** tab and enable the toggle for Safety Minimum Price

4. Select **No Safety Minimum Price** and save your changes
![image](https://help.pricelabs.co/galleryDocuments/edbsn1f2ad329700ef75deaf50415d36df87eb89cc0ec79421417e100896235c149452a483f2f86be8203a444fb3b3fdbdac6?inline=true)

### Updating Safety Minimum Price at Group or Account Level

You can apply SMP across multiple listings or groups if you manage several properties. By setting SMP at the group or account level, you ensure that all properties under your management benefit from historical pricing intelligence. This is particularly useful for property managers overseeing large portfolios where manual adjustments for each property would be time-consuming.

To apply Safety Minimum Price at the Group or Account Level, just follow the steps below:

1. Click on **Dynamic Pricing **at the top row and choose "**[Customizations](https://app.pricelabs.co/customization)**" from the dropdown

2. Navigate to "**Accounts**" or "**Groups**" then click the "**Edit**" button on the Account or Group panel

3. Go to the **All Customizations** tab and enable the toggle for **Safety Minimum Price
**
4. Configure your Safety Minimum Price and save your changes

**Important**: You can also disable Safety Minimum Price for a group or account by following the same steps and selecting **No Safety Minimum Price**
**Points to note**
1. If your account (i.e. your PMS or Channel Manager) does not support giving Nightly Revenue (without taxes, fees etc.) to PriceLabs, you won't be able to see the option of SMP.
2. If you are applying SMP at Group level, and if you manage listings with multiple PMS/Channel Manager, then SMP will only apply to listings in the group whose PMS/Channel Manager supports Nightly Revenue (without taxes, fees etc.) to PriceLabs.

### Using Safety Minimum Price for Pricing Profiles

1. If you use Pricing Profiles to segment your listings (e.g., high season vs. low season), SMP integrates seamlessly. 

2. If you use Pricing Profile with a defined SMP for a listing that does not support SMP, then SMP will not be applied for that listing.
