---
title: "How to Integrate PriceLabs with AirHost"
permalink: "how-to-integrate-pricelabs-with-airhost"
article_id: "388498000151523379"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airhost"
category: "dynamic-pricing/integration/a-f"
updated: "2026-12-15"
created: "2023-08-30"
tags: "airhost, misterplan"
---

# How to Integrate PriceLabs with AirHost

PriceLabs can** send daily rates** for up to **540 days **in advance to AirHost. Connecting your AirHost account to PriceLabs takes just a few minutes—follow the steps below to get started.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

1. Dynamic Pricing is available only in **AirHost ONE**.

2. Minimum Stay rules has to be set in the PMS or OTA as it is not possible to set this up in PriceLabs.
3. If you’re using the Airhost integration (I-API connection), updates like calendars and reservations are automatically pushed from AirHost to PriceLabs. If you need to change details such as the property name, please make the update directly in Airhost. Reconnecting the listing in PriceLabs will not apply these changes.

4. AirHost does not currently backfill historical reservations automatically when you connect your account to PriceLabs. If you would like historical reservation data to be pushed, please contact the AirHost Support team and request a historical reservation backfill. Their team can arrange a manual push on a case-by-case basis.

## **Step 1: Importing AirHost Listings into PriceLabs**

1. **Log in to your PriceLabs account.**
2. Click **"+ Add/Re-Import Listings"** in the upper-left corner of the dashboard.
3. In the pop-up window, search for **"AirHost"** in the list of PMS options.
4. Check the box for **"Allow AirHost to add listings to your PriceLabs account."**
5. Click **"Save"** to proceed.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1f8ea05322eaabb3e7e3fd03a6e211e4ca1cab91034a336abb040fa9edd1ed00bf7a52261d038ad6846f15395f8320bd?inline=true)

## **Step 2: Enable Dynamic Pricing in AirHost**

1. Log in to your AirHost account.
2. Navigate to **"Dynamic Pricing"** from the main menu.
3. Click **"Edit"** to open the **Dynamic Pricing settings**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn63000fa03b09185a56e004241dd46c51b7033187865d60310502366afc7c942e40fb4037c780100cbf3b06c875e19b04?inline=true)

4. Fill in the required details:
  - **Dynamic Pricing Brand:** Select **PriceLabs**.
  - **Login Account:** Enter your **PriceLabs login details**.
  - **Rate Plan:** Select the rate plan to be pushed to PriceLabs.
  - **Minimum and Maximum Price:** Set your preferred price limits.

5. Click **"Save"** to complete the connection.

![image](https://help.pricelabs.co/galleryDocuments/edbsn4a674922d87341019cbaa9ac58ddb1150f1e4315d4b0455c6eac8caf6770bb4ec40025af4b40ab4cfc44ca673df3a3dc?inline=true)

## **Step 3: Review & Sync Prices in PriceLabs**

1. Go to your **PriceLabs dashboard** and click **"Review Prices"** for your AirHost listings.
2. Finish setting up your listings following the [**Getting Started Guide**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide).
3. Click **"Save & Refresh"** to apply the changes.
4. When you're satisfied with the rates:
  - Toggle **on** the sync switches for your listing(s) and wait for the regular nightly sync.
  - Click **"Sync Now!"** to push prices immediately for individual listings.

## **Notes on Rate Plan**

- **Each listing can only be linked to one Rate Plan at a time** in AirHost.
- To switch to a different Rate Plan, users must **delete the existing listing record** first.
- Once deleted, users can add a new record, reselect the listing, and choose a new Rate Plan.
- After deleting the record, the **"Add Rate Plan"** link will appear again, allowing selection of a new plan.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through AirHost
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

## **Next Steps**

1. Review pricing and rules regularly.

2. Join an [**Intro to** **PriceLabs Live Training**](https://hello.pricelabs.co/training/#tab-training101) session for expert insights.

3. For any questions, contact us at [support@pricelabs.co](mailto:support@pricelabs.co).
