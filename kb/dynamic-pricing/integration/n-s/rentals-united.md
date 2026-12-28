---
title: "How to Integrate PriceLabs with Rentals United"
permalink: "rentals-united"
article_id: "388498000006733149"
source: "https://help.pricelabs.co/portal/en/kb/articles/rentals-united"
category: "dynamic-pricing/integration/n-s"
updated: "2026-02-26"
created: "2019-10-21"
tags: "pms integration, ru, rentls untied"
---

# How to Integrate PriceLabs with Rentals United

PriceLabs can send** daily rates, minimum stay requirements, weekly and monthly discounts, and length-of-stay pricing** to Rentals United listings for** up to 540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

-

**PriceLabs pricing must be enabled for all properties** in Rentals United.

### Step 1: Enable PriceLabs in Rentals United

1. Log in to **Rentals United**.

2. Click **Services **and enable **PriceLabs** as an active pricing provider under **Yield Managers**.
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=deemmdae9a09c6a3243af80d02b6573e6a9ad)
3. Click **Property Settings**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn91f2b9730db4514998fed17627d4cf9d3cf240c27e0e4906ea0ad750ed07b4817ddd8baccdd704e7c6eb6cbe26ebc37f?inline=true)

4. Ensure that **PriceLabs pricing is active** for all properties.
![selectedImg](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=deemm2aae8d933f4747ce8e11193a93786959)

### Step 2: Set Up a Season in Rentals United

- Your **Rentals United listings must have a season set up** to allow pricing updates.

  - Ensure that a **season is set for at least one year from today** to allow PriceLabs to sync rates successfully.

  - For more details, refer to the **Pricing section** in Rentals United’s documentation [**here**](https://docs.rentalsunited.com/external/en-gb/Content/RU-platform/Properties/5-Availability-and-price.htm?tocpath=Rentals%20United%20User%20Guide%7CMy%20properties%7CProperty%20content%7CStep%205%253A%20Price%20and%20availability%7C_____0).
![welcome7.png](https://rentalsunited.zendesk.com/hc/article_attachments/115004836569/welcome7.png)

### Step 3: Connect Rentals United to PriceLabs

1. Log in to **PriceLabs**.

2. Click **+ Add/Reconnect Listings** on your dashboard.

3. Select the **PMS / Channel Manager** tab.

4. Choose **Rentals United** from the drop-down menu.

5. Enter your **Rentals United Username/Email** and click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn79d8ce44e7257a0ece96057a72c5bc389d93f92bc23367a2cc6a6806f3e6f0228ebaa27bd0ef80463364ab6b45a0a084?inline=true)
You should now see your Rentals United listings on your PriceLabs dashboard.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your Rentals United account to verify updates

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Rentals United
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

### Incorrect EGP on OTAs (Airbnb, VRBO)
Ensure your Rentals United pricing seasons do not exceed the date range covered by PriceLabs
In case you are seeing an incorrect EGP on OTAs (Airbnb, VRBO), delete any "future" seasons in Rentals United that sit outside your active pricing data range.
When no pricing season is defined for a future date, Rentals United will not include those dates in the average calculation, preventing the EGP from being diluted.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Rentals United integration should run smoothly!
