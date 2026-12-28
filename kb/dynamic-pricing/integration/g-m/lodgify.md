---
title: "How to Integrate PriceLabs with Lodgify"
permalink: "lodgify"
article_id: "388498000006733161"
source: "https://help.pricelabs.co/portal/en/kb/articles/lodgify"
category: "dynamic-pricing/integration/g-m"
updated: "2026-01-06"
created: "2019-10-25"
tags: "promotions, promotional pricing, pms, add ons, lodgify, currency, integrations"
---

# How to Integrate PriceLabs with Lodgify

PriceLabs can send **daily rates, minimum stay requirements, Length of Stay (LOS) pricing adjustments, and extra guest fees** to Lodgify for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

- **Lodgify can only send listings to PriceLabs if they are associated with a Lodgify booking site.** If your listings are not live on a Lodgify booking site, contact **help@lodgify.com** to ensure they can connect to PriceLabs.
- **Minimum stay requirements must be set in PriceLabs** before syncing prices.

## Step 1: Prepare Your Lodgify Account

1. Log into your **Lodgify** account.
2. Click on the >> icon, select **Tools** and **Marketplace**.

3. Select **PriceLabs**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn86e054b4adf3fced211c865b7e2970854dd6ab016d12d94df40272d2cec0c23aa43b88c4de9695407266f10c99ad650d?inline=true)

4. Scroll to **How to set it up?** and copy your **Lodgify User ID and API Key**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb3084974b9bbe6e664e5eed363595426fe0d883573dfefb2265cfa7962bd479db19369f9896c6759acf9084fb4a785d4?inline=true)

## Step 2: Connecting Lodgify to PriceLabs

1. Log into **PriceLabs**.
2. Click **"Add your listings"** (if you have no listings) or **"Add/Reconnect Listings"** (if you already have listings).
3. Select **Lodgify** from the dropdown list.
4. Enter your **Lodgify User ID and API Key**, then click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn5bbb0786a1e325fa488928cde6abe4fd139f5729ff440a66d685e3814ed1f14c58d276ac4b08ddbbf0e1892fbaf8cc7b?inline=true)

Your Lodgify listings will appear on your PriceLabs dashboard.
## Step 3: Setting Up Necessary Customizations

A few customizations need to be set up in PriceLabs to be able to successfully sync with your Lodgify Account.

1. **Minimum Stay Restrictions**

  1. Lodgify integration requires min-stay to be sent from PriceLabs. You can also setup advanced min-stay settings, or date specific min-stay settings - the instructions can be found on in [**Setting Dynamic Minimum Stay Restrictions in PriceLabs
**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)
  2.

Lodgify applies **Minimum Stay Through**, meaning the highest **minimum stay requirement** within the selected booking period will apply., not the minimum stay upon check out. For example, if a guest wants to book **Feb 1 to Feb 3 (3 nights total)** but:

    - **Feb 1** has a **2-night minimum stay**,
    - **Feb 3** has a **5-night minimum stay**,

Then the guest **must book at least 5 nights** because Lodgify enforces the highest **minimum stay requirement** across the selected dates. For more information on this, please check: [**Understanding the Difference Between Minimum Stay on Arrival and Minimum Stay Through
**](http://help.pricelabs.co/portal/en/kb/articles/minimum-stay-on-arrival-vs-minimum-stay-through)

2. **Extra Person Fee**

  1. If you do have Extra Person Fee set up in Lodgify, it is important to set them up in PriceLabs too. This is because the data in PriceLabs will overwrite what is set in Lodgify. This ensures that the Extra Person Fee set in Lodgify does not get removed.

  2. You can follow this guide: [**Extra Person Fee
**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee)

## Step 4: Enable External Rates

After setting up the necessary customizations, it's time to enable to use for External Rates in Lodgify.

1. Log back in to **Lodgify**.

2. Click **Settings.**

3. Select **[External Rates](https://app.lodgify.com/#/reservation/settings/externalRates)** and turn ON the toggle under External Rates for the listings that you are syncing with PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8313e89fe396565f136e9134b7a0d5681e42a3252c56147f6145d509f9302f00743dc8d53be442ea32bfb67fa1462556?inline=true)

## Step 5: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Lodgify account to verify updates

## Where to View PriceLabs Prices in Lodgify

- Prices synced from PriceLabs **only appear in the Multi-calendar view** in Lodgify.
- The **Single calendar view does not reflect PriceLabs updates**.

- So, to ensure you're seeing the correct pricing updates, **always refer to Lodgify's Multi-calendar view**.

## Additional Features

### Setting Maximum Stay for Listings Connected to PriceLabs.

1. This feature allows to you set up Maximum stay for your listings' bookings.

2. The following steps have to be done in Lodgify

  1. Click on Availability option
  2. Click on edit icon for Maximum stay
![image](https://help.pricelabs.co/galleryDocuments/edbsn7b2e186872c96f7fee245ded713ee7e7bb9b339cb6bf2bdbd963698c10856719ad1155b4d18b41f437739a3f25e67740?inline=true)

  3. Enter max-stay
  4. Click on Save
![image](https://help.pricelabs.co/galleryDocuments/edbsn1b8a57b4d629d51acca058246ab6ccd313a4c8f1ec605db16e86209f0854610c3c3d5fe11254d2883f43b3d2c0798762?inline=true)

### Setting Length of Stay (LOS) Pricing Adjustments

1. This feature allows you to take consideration the number of days booked into final price.

2. Please note that the prices shown in when this is set, the prices shown in PriceLabs may not match the prices in Lodgify because:

  1. PriceLabs shows prices before applying LOS adjustments.

  2. Lodgify displays prices after applying the first LOS adjustment.

3. **If you have transitioned to the REST API Lodgify <> Airbnb connection**, Length of Stay Pricing adjustments set in PriceLabs will carry over to all channels automatically!

4. **If you are using the ******Lodgify <> Airbnb XML connection****, discounts and premiums set in PriceLabs will **carry over automatically** to most channels. However, for **Airbnb listings**, LOS discounts must also be configured in Lodgify. To apply the discounts from your Lodgify dashboard:

  1. Navigate to **Properties** and select the property you want to modify.

  2. Click **Channels** from the left-hand menu.

  3. Click the **three dots** next to the Airbnb channel and choose **Edit Settings**.

  4. Adjust the **Length of Stay discounts/premiums** as needed.

    1. For **Airbnb Pro**, once you save changes, Lodgify will send them to Airbnb **immediately**. However, **there may be a delay of up to a few hours** before they appear on Airbnb.

5. For Booking.com, Lodgify can update only daily, weekly and monthly rates. This means that any other length of stay will not be applied to Booking.com specifically. To ensure that your weekly and monthly rates apply in Booking.com, set up **Length of Stay (LOS) pricing adjustments in PriceLabs. **For more information, please feel free to reach out to Lodgify support.

## Troubleshooting Common Issues
**Issue: PriceLabs cannot fetch rates or a currency error appears**
**Cause**: No currency set in Lodgify or external rates are disabled.
**Solution**:

1. Disable **External Rates** in Lodgify.

2. Go to Lodgify’s **Rates page**, re-enter the **base rate**, and save.

3. Enable **External Rates** again.

4. In PriceLabs, click **Save & Refresh**, then **Sync Now**.

### Different rate settings in PriceLabs and Lodgify

As different settings can be set in PriceLabs or Lodgify, you can refer to the table below to identify where you can set a specific setting.

**
******

[](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee)

[](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)

[](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings)

[](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature)

[](https://help.pricelabs.co/portal/en/kb/articles/how-to-change-the-currency-of-a-listing)

[](https://help.lodgify.com/hc/en-us/articles/360020258214)

****

****

| Setting | Where to Configure |
|---|---|
| Nightly, Length of stay default rates | PriceLabs |
| Extra guest fee | PriceLabs * |
| Minimum stay requirement | PriceLabs |
| Seasonal Rates | PriceLabs |
| Check-in/Check-out Restrictions | Lodgify |
| Currency | Lodgify |
| Taxes and Fees | Lodgify ** |
| Give Guest the Best Price | This Lodgify setting will not apply |
| Short Stay Premium | This Lodgify setting will not apply |
| Check-in and -out restrictions | Lodgify (optional) |
| Booking Window | Lodgify (optional) |
| Advance Notice | Lodgify (optional) |
| Promotions | Lodgify (optional) |
| Add-ons | Lodgify (optional) |

* If the extra person fee is set on PriceLabs or Lodgify and then there is a change in reservation on Airbnb, the reservation changes will not include the Extra Fee per guest if the only change on the reservation is the number of guests. This is a restriction from Lodgify and is not something that can be controlled through PriceLabs. More on that can be read here.
** Promotions, Add-ons, and Taxes and Fees set in Lodgify are applied on top of your PriceLabs rates, they are not overwritten by PriceLabs. 

### Booking.com Monthly View When Connected Through Lodgify
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Lodgify integration should run smoothly!
