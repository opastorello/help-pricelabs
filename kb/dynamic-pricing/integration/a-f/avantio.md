---
title: "How to Integrate PriceLabs with Avantio"
permalink: "avantio"
article_id: "388498000006733137"
source: "https://help.pricelabs.co/portal/en/kb/articles/avantio"
category: "dynamic-pricing/integration/a-f"
updated: "2026-10-01"
created: "2019-09-20"
tags: "occupation rule, declared seasons, avantio, integrations"
---

# How to Integrate PriceLabs with Avantio

PriceLabs can send **daily rates, minimum stay requirements, check-in/check-out restrictions, and extra guest fees** to **Avantio **for up to **540 days** in advance.
## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
Before You Start

1. **You'll first need to contact Avantio support to obtain your username, password, and Provider ID. **Their contact details can be found on their website.
2. If you’ve recently added listings in Avantio, wait at least 24 hours before connecting them to PriceLabs.

3. For new properties, ensure that it has at least 1 photo assigned to it in Avantio so that it can be imported in PriceLabs.

## Step 1: Preparing Your Avantio Account
Before importing your listings, complete these tasks:

1. Ensure your listings are assigned to a rate season in Avantio.

2. Once you received your username, password, and Provider ID from Avantio, proceed to Step 2.

## Step 2: Connecting Avantio to PriceLabs

1. Log into PriceLabs and click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).

2. Select "**PMS / Channel Manager**"

3. Choose **Avantio **from the drop-down list and enter your account details.

4. Click "**Connect**".
![image](https://help.pricelabs.co/galleryDocuments/edbsnfbbba984d842cf8fab02762859323c4fd56d9027e265cc1419ebcce499341a83ae84647b2d27ae049ec34ad705ef6db1?inline=true)

5. Once connected, your Avantio listings will appear in your PriceLabs dashboard.

## Step 3: Setting Up Necessary Customizations

Head back to PriceLabs and set up the following for the listings you wish to connect to PriceLabs.

1. **Extra Guest Fee**: Please note that Extra guest fees must be set in PriceLabs. If not, existing extra guest fees in Avantio will be erased.

  1. In Avantio, adjust the **Occupation without supplement** setting to define the base guest count.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcTqlQM5dz7F-mOtKu2lwDl46tBXLusr63BmbKtktmtljJDmSCAPPByAgbEe4qVI541kOslX2TX0AQPBOCESsAZoD5G-9o_PdEoXiBg9c3KHblV1_zM4LOVPRUofayjyI6BGjhG?key=Qzk5Ot63ACPIGfNOoNotCBQG)
  2. In PriceLabs, configure Extra Person Fee to match this guest count.

    1. If extra guest fees are not set in PriceLabs, existing extra guest fees in Avantio will be erased during price syncing.

  3. You can check here for a guide: [**Extra Person Fee**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee)

2. **Minimum Stay Restrictions
**
  1. Minimum stay restrictions, including check-in and check-out rules, must be set in PriceLabs, or they will be wiped from Avantio once syncing begins. 

  2. Minimum stay updates from PriceLabs will overwrite existing occupancy rules in Avantio.

  3. **Steps:**
    1. In Review Prices, click** Edit **on the Customizations panel.

    2. Click "**Stay Restrictions**" and select either **Minimum Stay Settings** or **Check In - Check Out**.
    3. Set up your preferred rule. Please follow these guides to [**Setting Dynamic Minimum Stay Restrictions in PriceLabs**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights#2_Minimum_Stay_for_Last_Minute_Bookings) and [**Check-in & Check-out feature**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature#Setting_Up_Check-InOut_Restrictions).

## Step 4: Reviewing & Syncing Prices

1. Review your rates and settings in PriceLabs.

2. Enable Sync Prices to allow automatic nightly syncing, or click "Sync Now" to push updates immediately.

3. Check your Avantio account to verify the updates:

  1. Pricing will appear on your Rates page.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXesWhLhfunN3Ry9r1QKvx4DAdBwDF7_tN8KOVnyRU4v19SDgcQGl-MvqJ49pD4g__iBLqZJRDdVDkJAcBdt9wVe8uaFl7tumssvfeZlEkEYK4KPUgUFU1zlgLxkFnmFqZd31YAt?key=Qzk5Ot63ACPIGfNOoNotCBQG)
  2. Minimum stays will be listed under the Rules page.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXccKbZ4z3AL9x8c854onUTrPTL5Pt_dTSBhDUDiGUo_s117_dv4Yh8AWrVF0nAbh1gvMc9kmobfRMDhH0ynzlibNKp-Yuf5ban1ITC-myKsfizNHoPbItf4WFezEgWEMezp3kIz?key=Qzk5Ot63ACPIGfNOoNotCBQG)

## Step 6: Configuring Length of Stay (LOS) Adjustments - Optional Step
PriceLabs allows you to set discounts or premiums based on the length of stay.

1. You can follow this guide: [**Length of Stay Pricing Adjustments**](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing#Before_You_Start)
2. Enabling LOS customizations may erase existing discounts/supplements in Avantio.

### Steps to Enable LOS Adjustments:

1. In Review Prices, click **Edit **on the Customizations panel.

2. Navigate to the **All Customizations** tab, select and enable **Length of Stay Pricing Adjustments**.

3. Click "**Edit Adjustments**" and configure rules based on stay duration.

  1. All the fields for Premium/Discount are required to be entered. ("Add another night" will allow you to enter another rule) 

  2. The stay length value should be greater than the previous stay length, and it uses the "greater than or equal to" logic (ex. for ≥ 1 stay length, if the next stay length is ≥ 5, then the adjustment for ≥ 1 covers 1 to 4 nights)

  3. If your highest LOS is a premium, it will apply to nights up to 180 days in Avantio. For example, in the below LOS setting, the last entry is a premium and so, a premium of 5% will be applied for length of stay up to 180 nights. For LOS > 180 nights, no premiums will be applied.

  4. **NOTE**: Setting Min/Max Prices through LOS Adjustments is not possible for Avantio listings. Only the LOS premium and discount percentages can be pushed from PriceLabs.

     ![image](https://help.pricelabs.co/galleryDocuments/edbsna16f395693ba12443b996e4065b3bf9ade1088f3122d04beabaa1fcb7f0008a10f0b5fb49ca6285cb546c364a08b1aba?inline=true)
## Step 7: Setting Maximum Stay Limits

1. By default, PriceLabs pushes the maximum stay back to Avantio when it is set in Avantio.

2. However, because Avantio uses a rolling window for availability, the last day that becomes newly available does not automatically have the maximum stay applied.

3. To ensure your max stays are retained:

  1. Set up your maximum stay at the account level in Avantio.

  2. Alternatively, to set max stays per listing, you must be using the new API (imported using Provider ID).

    1. If you imported your listings from Avantio using the Provider ID, PriceLabs can pull max stays and update them back into Avantio, ensuring that max stays do not get wiped after connecting to PriceLabs.

    2. If you imported your listings from Avantio without Provider ID, PriceLabs cannot pull max stays or update them back into Avantio.

**
## Troubleshooting Common Issues

### Issue: Expired Occupation Rule in Avantio
If a minimum stay requirement was previously synced from PriceLabs but later toggled off, this may result in an expired occupation rule.
**Solution: **If this happens, simply toggle on the min-stay switch and set a 1-night requirement, then press the Sync Now button for that listing to resolve the issue.

### Issue: "Unable to get rate data from Avantio. Have you declared seasons in Avantio?"
If no seasons have been set in Avantio, you may encounter an error.
**Solution:**
1.  To fix this, create some seasons for future dates in Avantio and try again - note that after you create seasons in Avantio, it might take some time for it to show up in our feed.

2. Lastly, if seasons are created for some dates and not all, the dates with no seasons will show up as unavailable. When we update prices, a season will be created for each date that is updated by PriceLabs.

### Booking.com Monthly View When Connected Through Avantio
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)**
#

 Next Steps

1. Continue to set up your listings following the [**Getting Started Guide**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)**.
**
2. Regularly review your pricing and occupancy rules.

3. Join one of our [**Intro to PriceLabs Live Training**](https://hello.pricelabs.co/training/#tab-training101) Sessions or further insights.
With these steps, your PriceLabs-Avantio integration should run smoothly, ensuring accurate pricing and booking rules across platforms!
