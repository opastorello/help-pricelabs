---
title: "How to Integrate PriceLabs with Avaibook"
permalink: "how-to-integrate-pricelabs-with-avaibook"
article_id: "388498000227744376"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-avaibook"
category: "dynamic-pricing/integration/a-f"
updated: "2025-08-05"
created: "2024-06-04"
tags: "avaibook"
---

# How to Integrate PriceLabs with Avaibook

PriceLabs can send **prices, minimum stays and extra person fees **to **Avaibook** for up to **540 days **in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

1. Listings that can be rented as a whole will be imported as single whole listings in PriceLabs.

  1. Listings where each room type can be rented separately (and the whole property cannot be rented as a unit) will have each room type imported as a separate listing in PriceLabs. For such room types, the first unit must always remain active in Avaibook.
  2. If the first unit is deleted, you will need to re-import the listing, which will create a new listing in PriceLabs.

2. Since Avaibook provides prices exclusively in EURO, all listings imported into PriceLabs will have 'EURO' set as the default and only currency.
3. If Minimum Stay Restrictions and Extra Person Fees are pushed from PriceLabs and later turned OFF, the previously set values will be overwritten with the property's default settings in Avaibook from the next sync onwards.

## **Step 1: Import Avaibook Listings into PriceLabs
**

1. Log in to your PriceLabs account.

2. Click **Add/Reconnect Listings** in the upper-left corner of the dashboard.

3. In the pop-up window, select "Avaibook" in the PMS list.

4. Click **Connect with Avaibook** to proceed.
![image](https://help.pricelabs.co/galleryDocuments/edbsncf1795813a266b809879d54b8667d069866f38e354c8135b45c33a5368d9cf339834b7d2cf01d53af7a257492d80f219?inline=true)

## **Step 2: Authorize PriceLabs in Avaibook
**

1. You will be redirected to Avaibook and asked to log in to your account if you are not yet logged in. Otherwise, proceed to step 2.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1890ec0af2b3e57ad4eb1aab21bd1b99bb13286b7ee2a73827ae3637de386426de08cb28fffeffbf7116da85fe13ca73?inline=true)

2. Authorize PriceLabs to access your listings in Avaibook.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a137f41c91c367f5cc84f65546a68417719469c618c187848f630839010084b91?inline=true)

3. After authorization, you will be redirected back to PriceLabs, where you can review your imported listings.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Avaibook account to verify updates

## Additional Setup Options

If you wish to set up Minimum Stay Restrictions and Extra Person Fee, please ensure that they are set up in PriceLabs. You can follow these guides:

1. [**Minimum Stay Restrictions **](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)**
**
2. [**Extra Person Fee
**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee)

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Avaibook
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Avaibook integration should run smoothly!
