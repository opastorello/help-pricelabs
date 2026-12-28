---
title: "Pricing Customizations"
permalink: "pricing-customizations"
article_id: "388498000006733129"
source: "https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations"
category: "dynamic-pricing/customizations/customizations-overview"
updated: "2026-11-24"
created: "2019-09-19"
tags: "orphan days, discounts, far-out, last minute, minimum weekend price, custom seasonal price, orphan gaps, orphan, customizations, custom profile, orphan gap"
---

# Pricing Customizations

PriceLabs provides data-driven pricing recommendations for vacation rentals and Airbnb listings to optimize bookings and revenue. However, we understand that hosts and property managers may want to customize pricing based on their preferences and listing observations. This guide explores the available pricing customizations.

Price customizations allow you to adjust various aspects of your pricing strategy, including last-minute discounts, orphan day pricing, weekend pricing, and occupancy-based adjustments. These customizations can be set at the listing, group, or account level.

# **Benefits of Pricing Customizations**

- Personalize pricing strategies to align with your business model.

- Improve revenue management by optimizing last-minute and orphan day bookings.

- Adjust weekend and far-out pricing to reflect demand patterns.

- Fine-tune occupancy-based adjustments for better control over price fluctuations.

# **Available Customizations**

## **Last-Minute Prices** 

By default, PriceLabs applies a gradual 30% last-minute discount over the next 15 days. However, you do have the option to customize last-minute prices. For more information, please check: 

1. [**Last Minute Prices **](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices)(Article)

2. [**Last Minute Prices**](https://youtu.be/eGPygf6byrg?feature=shared) (Video)

## **Orphan Day Prices** 

With the Orphan Day Prices customization, you can adjust your rates to attract bookings and fill the gaps in your calendar. PriceLabs automatically applies 20% discount to orphan days of 1-2 open days between bookings if you are on the Old Al. You can modify this by:

1. Setting Different Pricing for Weekdays and Weekends.

2. Applying Up to 5 Orphan Gap Ranges.

3. Choosing Between Fixed Price or % Discount/Premium Adjustments.

4. Turning Off Default Orphan Day Adjustments if Needed.

![image](https://help.pricelabs.co/galleryDocuments/edbsnc8aec6c23d0f5199e1d22ab2fa0ce7a8ddd5d3a60e96f17df0daa58b39f96e6ff161a86a659c5a96a0461c6f1243a62b?inline=true)

Orphan days refer to gaps of 1-2 nights between existing bookings, which can be difficult to fill. PriceLabs automatically applies a **20% discount** to orphan days by default, but you can customize this to better match your strategy.

You have two options for applying pricing adjustments:

- **Fixed Pricing:** If a gap falls within a defined range, a set price applies. For example, if you set a rule for **gaps of 1-2 nights within the next 7 days**, you could specify a fixed price of **$200 on weekdays** and **$250 on weekends**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn03351db4cd35f1bf491dc6869b7947593c0fb02b5b89302940405d17e9bac4370ef9abde7b092ab4324f6b85ee35411a?inline=true)

- **Percentage-Based Adjustments:** You can apply either a **Discount** or **Premium** as a percentage. For example, you could set a **20% discount on weekdays** and **15% discount on weekends** for **gaps of 3-4 nights**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn64d1e8b54b28943fff1be24b7c5fd2fa6d5ccffc1dab693d29ca5884e43df756f55ecb03ff4955e1185aaf42f14e1b9a?inline=true)

- **Disabling Orphan Day Adjustments:** If you want to completely turn off orphan day pricing adjustments, select **"No Orphan Day Adjustment"** from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd7134fa243df9a20c11109a868a6c6e1f2463a2f5e94fca19babcbab3a842d38afcb20b5922924ea5cb11526a976396f?inline=true)

### Reminders

- **Multiple Rules for the Same Gap Nights:** You can apply the same number of orphan gap nights to multiple rules for different date ranges.

- **Ascending Order Rule Application:** The number of nights should be set in ascending order. (E.g., a rule for **1-2 night gaps** must be applied **before** a rule for **3-4 night gaps**).

- **Multiple Rules for the Same Day Range:** The same "apply only within" date range can be assigned to different rules.

### **How Orphan Day Pricing Interacts with Other Discounts**

If an Orphan Day is also a **Last-Minute Day** or an **Adjacent Day**, and multiple discounts or premiums apply, PriceLabs follows these prioritization rules:

1. If all are discounts, the largest discount applies (to prevent excessive discounts).

2. If all are premiums, all premiums apply.

3. If two rules are discounts and one is a premium, the largest discount + the premium will apply.

4. If one rule is a discount and two are premiums, both premiums and the discount apply.

### **Examples of How Price Adjustments Are Applied**

**Example 1:**

- Orphan Day Discount: **40%
**
- Last-Minute Discount: **30%
**
- Adjacent Day Discount: **20%
**
- **Applied Discount:** **40% (Largest Discount)**

**Example 2:**

- Orphan Day Discount: **40%
**
- Last-Minute Discount: **30%
**
- Adjacent Day Premium: **20%
**
- **Applied Adjustments:** **40% Discount (Orphan Day) + 20% Premium (Adjacent Day)**

**Example 3:**

- Orphan Day Premium: **40%
**
- Last-Minute Premium: **30%
**
- Adjacent Day Discount: **20
**
- **Applied Adjustments:** **All three apply (Orphan Premium 40%, Last-Minute Premium 30%, Adjacent Day Discount 20%)
**

*Note:* If multiple discounts/premiums apply, the system follows a prioritization rule where the largest discount or all premiums are applied.

You can watch the video guide here: [**Orphan Gap**](https://youtu.be/BDAxbtoY6w4?feature=shared)
## **Day of Week Pricing Adjustments**
Day of Week Pricing Adjustments allows you to add a premium or discount on specific days on the week. Here are a few important details about this:

1. Our dynamic pricing recommendations already factor in day-of-week trends. So, this **customization is generally not needed for most users**.
2. Unlike Last-Minute Adjustments and Orphan Day Prices, any adjustments made here will be applied on top of our default recommendations, not replace them.

### **When Should You Use This?**

- If you observe **consistent trends** that differ from our defaults.

- Example:

  - Corporate housing may see higher demand on weekdays due to business travelers.

  - **Vacation rentals** may see **higher demand on weekends** from leisure travelers.

**How to Apply Adjustments**

- Enter a **percentage-based adjustment** to modify pricing **for specific days of the week**.
-
**Ranges:** Adjustments can be set between **-75% and 500%**.

-
**Blank fields:** Leaving a box blank means **no adjustment** for that day.

-
Can be applied at **listing, group, or account level**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn43f011fffa5b1ff0fe5ab925e48f583971f54e442c769fa9641568df2b87e036500458d5f67b1120cfa520cf545dd88a?inline=true)

You can watch the video guide here: [**Day of Week Pricing Adjustments**](https://youtu.be/WKeS1sCoW8k?feature=shared)
## **Occupancy-Based Adjustments** 

Occupancy Based Adjustment applies discount or premium to your rates depending on your listing's occupancy percentage. By default, the discount and premium is based on the table below.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfe8b5fda33f5e749fe2fa4aac60b3dff93a337205a76e4477c05bdcd98199b35fb394012a37454233fc729d427f96948?inline=true)

However, you do have the option to customize this. For more information, please check: 

1. **[Occupancy Based Adjustments](https://help.pricelabs.co/portal/en/kb/articles/occupancy-based-adjustments)**[** **](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices)(Article)

2. **[Occupancy Based Adjustments](https://youtu.be/Npg7PzVRGNs?feature=shared)** (Video)

## **Weekend Adjustments
**

### Weekend Days
Our algorithms use Friday and Saturday nights as the default weekend days for various customizations, like minimum weekend price and dynamic minimum stay. With this customization, you can change that! This can be very useful if:

1. You're in destination locations where people come for longer stays (so you might want to define the weekend as Thu-Fri-Sat, or Fri-Sat-Sun, or Thu-Fri-Sat-Sun)!
2. You're in a location where weekends are shifted, like Thu-Fri in the Middle East.
![image](https://help.pricelabs.co/galleryDocuments/edbsn676170ac01ef5be4bb042f010e0ec4bff1c568f2861431da7c601addd30ef1ccdbdf9c8974d98dab1abc8f2dd457ee40?inline=true)

### **Minimum Weekend Prices
**

Set a separate minimum price for weekends, using one of these methods:

- **Fixed Price:** Set a specific minimum weekend rate.

- **% Change on Base Price:** Adjust based on the base price.

- **% Change on Minimum Price:** Adjust based on the set minimum price.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8c87c16ee7d7f38301db93dc49e35d54d0dada2b2d8fc657f29a038e0b48dbc641c329f35ec07ed7568e47d6562463fd?inline=true)

Please note that if you use both the Minimum Far Out Pricing and the Minimum Weekend Pricing, if you use the % based option, then both adjustments will be used for far-out weekends. 
You can watch the video guide for **Minimum Weekend Prices** and **Weekend Days** here : [**Weekend Adjustments**](https://youtu.be/1k8Fuz2UUyo?feature=shared)
## **Minimum Far-Out Price
**
If the **Far-Out Min Price** is **lower** than the listing’s **Minimum Price**, it will have **no effect** (since prices won’t drop below the Minimum Price).

1. This allows **two levels of minimum price settings**:

2. *Example:* Set an **overall Minimum Price of $120**, but a **Far-Out Minimum Price of $160** beyond 15 days.

  1. In this case, prices will only go **below $160 for last-minute bookings**.

3. If you click the drop-down here, you'll see three options: 

  1. **Fixed Price:** Set a flat minimum for far-out dates.

  2. **% Change on Base Price:** Adjust based on the base price.

  3. **% Change on Minimum Price:** Adjust based on the minimum price.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0c3dcff8ae22a8af5d895bed5064acc2679f7f4796c6eebd51c986bc840adcdd0c5d995d7d8434cea1c72c60dc852800?inline=true)

4. Please note that if you enter discounts using the % change options, your rates will not drop below your listing's set minimum price. 

You can watch the video guide here : **[Far Out Prices](https://youtu.be/JRh_1WWYcvM?feature=shared)**

## **Custom Seasonal Prices** 

By default, PriceLabs already account for the seasonality for your prices. However, there may be instances where the market cannot properly show your listing's seasonality. This customization can be used to set seasonal minimum, base, and maximum prices for your listings throughout the year. If you leave any price field blank, the system will take the listing's default prices.

For more information, please check: 

1. **[Seasonal Pricing Settings](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings#) **(Article)

2. **[Custom Seasonal Prices](https://youtu.be/lxplPY8B2Uk?feature=shared) **(Video)

## **Applying Customizations
**
From the **Pricing Dashboard**, "**Review Prices**" then click "**Edit**" on the **Customizations panel**. Once the **Customization Window** appears, click **All Customization** and set up the customization you with to apply.
![image](https://help.pricelabs.co/galleryDocuments/edbsn6f5f8dc83da049734c0950dd99aa655f6833a35476779ea0b4d2eb94ab24ffe522fa00da342b45e30db03028e1b75e29?inline=true)

## Verifying That the Customization Is Applied

1. **Customization Panel: **You can find the list of all customizations applied to the listing on the left side of the calendar.
![image](https://help.pricelabs.co/galleryDocuments/edbsne3439544290fbb531ccb6dbac3dca7fa357874dfb6c8957d7810f68c2fb6819d96259b4e8ec942f083a237b3c80d36d3?inline=true)
2. **Price Explanation**: You can hover your mouse on the prices on the calendar and you will see the breakdown of the price. You will also find the customizations applied.
![image](https://help.pricelabs.co/galleryDocuments/edbsna0b45e09e0a54ca61c2a685cdaa19f2fff82a1b4e48cb3b45fb50d79a49df5afe10ed6dd022028e2e828f27f5dedacde?inline=true)

## Account and Group-Level Customizations 

And that's not all! If you want to apply certain customization for all listings in your account or groups of listings, you can use the [**Customization page**](https://pricelabs.co/customization). The group/account level settings will be ignored for listings with their own specific customization. The account level settings can be set for each PMS/channel you use. This page also lets you quickly review and update customizations on each listing individually. You can read more about bulk updating using account and group-level customizations [**here**](https://help.pricelabs.co/portal/en/kb/articles/account-group-customization). 
## Advanced Customizations

We have added some more advanced customizations that may be helpful for you:

1. [**Adjacent Day pricing customization**](https://help.pricelabs.co/portal/en/kb/articles/adj)**
**
2. [**Portfolio occupancy adjustments**](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments)
3. [**Pricing offsets for mapped listings**](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings)
