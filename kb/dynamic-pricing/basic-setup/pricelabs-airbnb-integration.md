---
title: "PriceLabs - Airbnb integration, common questions, and errors"
permalink: "pricelabs-airbnb-integration"
article_id: "388498000075913799"
source: "https://help.pricelabs.co/portal/en/kb/articles/pricelabs-airbnb-integration"
category: "dynamic-pricing/basic-setup"
updated: "2026-05-08"
created: "2022-06-20"
tags: "smart pricing, faq, common questions, airbnb"
---

# PriceLabs - Airbnb integration, common questions, and errors

## **Before You Start
**
If you use a PMS (Property Management System) or Channel Manager, you must integrate PriceLabs with your PMS—not directly with Airbnb or Vrbo.

Here's a quick guide on [How to Check if a PMS is Connected to Your Airbnb Account.](https://help.pricelabs.co/portal/en/kb/articles/how-to-check-if-a-pms-is-connected-to-your-airbnb-account)
#### **Airbnb Long-Stay Pricing Limitation (47+ nights)**

Airbnb has an internal limitation when calculating prices for **extended stays**:

- Normally, Airbnb adds up the **exact nightly rate** for every single night.
- However, for bookings of **~47 nights or longer** with **many unique price points** (due to highly dynamic pricing, seasonality, events, etc.), Airbnb may switch to an **"estimated" average daily rate** instead.

This estimated average is often **lower** than the actual sum of your nightly rates, which can **undervalue** the booking for the host.

This is not widely documented by Airbnb but has been reported by hosts and multiple PMS partners.

**Who should pay attention?**
Especially **mid-term rental hosts** (28–90+ nights) using dynamic pricing.

**How to minimize the risk:**

- Set a **Maximum Stay** rule in Airbnb (e.g., 28 nights) to avoid rare long bookings that trigger this.

**Settings to Keep on Airbnb**
1. **Length of stay discounts**

  1. Keep your weekly, monthly, and custom LOS discounts on Airbnb, as these cannot be set in PriceLabs.

2. **Fixed Price per month**

  1. If you set fixed monthly prices, you can leave this setting on Airbnb, as PriceLabs will not override it.
![image](https://crmplus.zoho.com/supportapi/api/v1/threads/388498000114048758/inlineImages/edbsn0f3b392270d46d56491b0079beb9103c7723fb240c9f40b043184113c66c2086d9e0975da89ef12488a6c28e63a3198f529a4e8049d8197b3b2356b9a072de408724c0c055ed895621da04fc6e96f375?et=186add89670&ha=abee820a02a1e312edd2ca25cbaa80a1436d9f8b4dbba73795d1e783b286b5c2&f=1.png)

## Settings to Remove from Airbnb

1. **Early bird / Last minute discounts**

  1. We recommend removing these discounts, as PriceLabs already applies Last-Minute Discounts and a Far-Out Premium (opposite to 'early bird') by default.

2. **Rule-sets and Promotions**

  1. Check your Airbnb calendar for any active rule-sets, discounts, or promotions. Remove them as they override prices pushed by PriceLabs, leading to mismatches. 

3. **Airbnb Custom Promotions**

  1. Airbnb calculates custom promotions based on the median price of the listing over the past 30–60 days, not the prices from PriceLabs. For more details, refer to Airbnb’s guidelines on custom promotions.

### How to Check for Rule-Sets:

1. Go to Airbnb's Multicalendar or the individual listing calendar.

2. Click on the affected dates, and check the right-hand panel for rule-sets.

3. Remove any rule-sets to prevent overrides.

**Airbnb Multicalendar view:**
![image](https://help.pricelabs.co/galleryDocuments/edbsnf50807f3d0df121477b994bf62f0dce3375bd75b64fed9b788f0f67daadc365ce8a2bc1489407ff9034bbcbad0960894?inline=true)

**Airbnb individual calendar view:***![image](https://help.pricelabs.co/galleryDocuments/edbsnf50807f3d0df121477b994bf62f0dce32a3d43febff2892095790bf989aa28ab6afba72a119a00ece35f2501ced1ff88?inline=true)
*
## Airbnb FAQs and Common Issues *
*

### Should Airbnb's Smart Pricing be on or off?

Smart Pricing on Airbnb **must always be turned off **when syncing with PriceLabs, as it overrides the dynamic rates pushed by PriceLabs. Additionally, when syncing through a PMS or channel manager, Smart Pricing must remain off to ensure that the rates from PriceLabs update successfully on Airbnb.![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=3smfz07f25aee95d8407cbcbb52d2deb8f40a)

For any questions on how Smart Pricing affects your ranking in Airbnb search results, see Airbnb's help article [**here**](https://www.airbnb.com/help/article/39/how-search-results-work). 

### There was an error while updating pricing to your Airbnb listings!

If you recently changed your Airbnb password, or if Airbnb requires re-authentication, you'll need to re-establish the connection with PriceLabs by following the integration steps [**here**](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration). 

If your Airbnb listing has been **snoozed**, **delisted**, or the **calendar is blocked for the next 365 days**, PriceLabs will be unable to update rates for that listing. In such cases:
1. Toggle off the **PriceLabs sync switch** for the affected listing until the calendar becomes available.

2. If the calendar is not blocked but you still encounter this error, please submit a **support ticket.**

**Tip**: To check your calendar’s status:

- Open your listing page in a private browsing window.
- Verify if the calendar is visible. Sometimes, listings may appear blocked to PriceLabs but not in the host view.

### You’ve set a maximum stay of 28 nights. Choose a minimum stay less than that.

If you encounter this error and do not have a stay requirement longer than 28 days, review your Date Specific Overrides. This error often occurs when a fixed rate is mistakenly entered in the Min-Stay Requirement section while setting an override.

### You do not have permission to access this resource.

If your Airbnb listing is not live—either because it’s snoozed or a new listing that appears live on your host dashboard but hasn’t been published to guests yet—you may encounter the following errors in PriceLabs:

- **This listing is no longer available.**
- **You do not have permissions to access this resource.**

To check if your listing is unlisted on Airbnb:

1. Open a **private browsing window** in Chrome or Firefox.
2. Enter your listing URL in the format: `[https://www.airbnb.com/rooms/XXXXXX](https://www.airbnb.com/rooms/XXXXXX)`, replacing the Xs with your listing ID.

**What to Look For:**

- If Airbnb shows a banner stating **"This listing is no longer available"** or redirects you to the Airbnb homepage, your listing is not live.
- To resolve this, make your listing live on Airbnb and wait a few hours for it to update in Airbnb’s API. Afterward, you should be able to review prices in PriceLabs.

### Custom Trip Lengths
When PriceLabs syncs with Airbnb, the minimum stays are saved in Airbnb as '**Custom Trip Lengths**', which can be found under '**Pricing & Availability**' in your listing details. This is not an issue, and you should not remove them, as these settings will be created or overridden every time PriceLabs syncs with Airbnb.
### Crossed out prices on Airbnb

Airbnb calculates each host’s average price by analyzing the **median price** over the past 60 days. If a host reduces their price by **10% or more below the median** for a specific date, Airbnb highlights the discount by crossing out the original price. Discounts such as **last-minute discounts**, **orphan day discounts**, or **date-specific overrides** set in PriceLabs can also result in crossed-out prices on Airbnb. For more details, visit Airbnb's guide [**here**](https://www.airbnb.co.in/help/article/2718/why-some-prices-are-crossed-out?locale=en&_set_bev_on_new_domain=1637122638_ZTFmYjMzZTI1OWU3).

### Custom Promotions

Airbnb tracks pricing over a 60-day period to determine the typical rate for any given date. When a promotion is created, the Airbnb system calculates the median price for that date based on the last 60 days of pricing data. This is done by arranging all recorded prices from lowest to highest, with the median price being the value that falls in the middle of the range. Due to this, the prices used for promotions may not always match the most up-to-date prices set in PriceLabs. For more details, visit Airbnb's guide [**here**](https://www.airbnb.ie/help/article/2721).
