---
title: "How to Integrate PriceLabs with Cloudbeds"
permalink: "how-to-integrate-pricelabs-with-cloudbeds"
article_id: "388498000115080097"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-cloudbeds"
category: "dynamic-pricing/integration/a-f"
updated: "2026-09-03"
created: "2023-03-01"
tags: "cloudbed, cloudbeds, cloud beds"
---

# How to Integrate PriceLabs with Cloudbeds

PriceLabs can send **rates, minimum stay requirements, check-in/check-out restrictions, ****and extra person fee** to **Cloudbeds** for dates up to **540 days in advance**.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

1. If you wish to set up [**Extra Person Fee**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee) for your Cloudbeds listing, please reach out to [support@pricelabs.co](mailto:support@pricelabs.co) so it can be enabled for your account.

  1. Important Notes:
    1. For Cloudbeds listings, the extra person fee set in PriceLabs will apply equally to both adults and children.
    2. The trigger (i.e., the number of guests beyond which the extra fee applies) is based on the number of adults and children included in prices within Cloudbeds, not the trigger defined in PriceLabs. Therefore, the trigger set in PriceLabs will be ignored, and only the extra fees will be pushed to Cloudbeds.

## **Step 1: Connect Cloudbeds to PriceLabs**

1. Log into your PriceLabs account.
2. Click **“Add Your Listings”** on the PriceLabs dashboard.
3. From the dropdown menu, **select "Cloudbeds"**.
4. Click **“Connect with Cloudbeds”**—you will be redirected to Cloudbeds for authorization.
![image](https://help.pricelabs.co/galleryDocuments/edbsncb45137a5f7a6c6871a2e7c22bfd2becb54107f31fac52931182800c5e8f06f0cc194d0ab650eb41802686d1b83f81a3?inline=true)

5. **Log into Cloudbeds** (if not already logged in).
6. Authorize PriceLabs and choose to connect **all properties** or **specific properties** (for Cloudbeds group accounts).
![image](https://help.pricelabs.co/galleryDocuments/edbsn4567e299542b3c033f82c9daa3169125d890c301389abf38de628963c5840feae41190ebd7882068e11a5bee242d9a75?inline=true)

7. Click **"Allow Access"** to proceed.
![image](https://help.pricelabs.co/galleryDocuments/edbsn5d9d3089350564940e93cab2d2aef7e1f9b5358cf35410834f365e3f4ac2a26657927e9c09a3a964c25e35fcb8ec05b0?inline=true)

Once authorized, you’ll be redirected to PriceLabs, where you can review your imported properties and their pricing.

## **Step 2: ****Setting Bedroom Count in PriceLabs**

Cloudbeds does not send **bedroom count** information to PriceLabs, so you’ll need to set it manually:

1. Navigate to **Dynamic Pricing → [Manage Listings](https://pricelabs.co/mappings)**.
2. Click the **pencil icon** (✏️) under the **BR Count** column.
3. Select the correct **number of bedrooms** and click the **check button** (✔️) to save.
![image](https://help.pricelabs.co/galleryDocuments/edbsn55d2fbee5239acec51e7b028b6e2f8b25fe048fd62a4a8624664eb3c33af76a0bff4c7584c297bc73ffaeec14027c55d?inline=true)

## **Step 3: ****Rate Plan Management & Adjustments**

PriceLabs updates **base rate plans and all non-derived rate plans** for all room types in Cloudbeds. Rates will only update **within the intervals defined in Cloudbeds**—any dates outside these intervals **will not be updated**.

To ensure seamless updates:

- **Define base rates for at least 365 days from today** in Cloudbeds for all room types where PriceLabs will send pricing.
- **Turn off "ACTIVE FOR SOURCES/BOOKING ENGINE"** for rate plans without active intervals.

Each property requires a **default rate plan**, which determines the pricing updates from PriceLabs. The **first imported rate plan** will be set as the default, but you can change this later in **Rate Plan Customization**.

To modify the **default rate plan** or apply an **offset adjustment**:

1. Navigate to the **[Pricing Dashboard](https://app.pricelabs.co/pricing)** → **Review Prices**, and click **"Rate Plan Customization"** beside the Calendar.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsne4697c48ce3b45c5984a4a535b3a795efa665202db26b553e86cd8982af87695b06e1e12ce9e31253ae46b4796b89fda?inline=true)
2. Choose an adjustment type:
  - **Fixed amount**
  - **Percentage-based amount**

3. Select an **update type**:

  1. **"Price and Restrictions"** (updates both price and restrictions)
  2. **"Price"** (updates only the daily price)
  3. **"None"** (skips that rate plan entirely)
![image](https://help.pricelabs.co/galleryDocuments/edbsn3dab7e88632b3892309666401e55d5173a5206a89cb0c81638a006ca8539f372e68d201817d7af4fac09117bf596adce?inline=true)

Dates outside the selected rate plan's interval will appear as Unavailable (grayed out) in PriceLabs.

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Cloudbeds account to verify updates

## **
**Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Cloudbeds
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## **Limitations & Workarounds
**

- Cloudbeds **does not support Length of Stay (LOS) adjustments** via PriceLabs.
  - However, you can achieve similar effects using **Rate Plan Adjustments**.

## **How to Disconnect PriceLabs from Cloudbeds**

- **Turn off the sync toggle** in PriceLabs or **delete the listing** from your account ([**How to Pause, Cancel, or Delete your PriceLabs account?**](https://help.pricelabs.co/portal/en/kb/articles/pausing-your-subscription#Things_to_note_before_stopping_your_PriceLabs_Subscription)).
- Once the **sync is togged off/deleted** in PriceLabs, you can **[disconnect PriceLabs directly from the Cloudbeds PMS](https://myfrontdesk.cloudbeds.com/hc/en-us/articles/219774407-How-to-disconnect-an-app-from-Cloudbeds-PMS)**.

**Cloudbeds Room Blocks & Out-of-Service Rooms** automatically **deduct total availability** in PriceLabs.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-fewo.cloud integration should run smoothly!
