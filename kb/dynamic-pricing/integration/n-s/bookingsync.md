---
title: "How to Integrate PriceLabs with Smily (formerly BookingSync)"
permalink: "bookingsync"
article_id: "388498000006733151"
source: "https://help.pricelabs.co/portal/en/kb/articles/bookingsync"
category: "dynamic-pricing/integration/n-s"
updated: "2026-05-21"
created: "2019-10-21"
tags: "bookingsync"
---

# How to Integrate PriceLabs with Smily (formerly BookingSync)

PriceLabs can send **daily rates, minimum stay requirements, weekly and monthly discounts, extra guest fees** and **length of stay pricing adjustments** to Smily for dates up to 540 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. Listings under 1 Smily account cannot be split into multiple PriceLabs account

## Step 1: Connecting Smily to PriceLabs

1. Log into PriceLabs.

2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).

3. Select "PMS / Channel Manager" and choose "**BookingSync**" from the dropdown.

4. Click on **Connect with BookingSync**

## Step 2: Connect & Setup in Smily

1. Log in to your Smily account.

2. Set initial rates for all properties in Smily

  1. Navigate to **Rentals** and click on your property
![image](https://help.pricelabs.co/galleryDocuments/edbsn315c8cdc1a6dd60982addd869e31bd1a02a09a3527e28a482987731901830f0a1247ae652f91c8e5a9483c4d08664e04?inline=true)

  2. Access the **Rates** tab, set a **Base Rate**, and click **Save**
![image](https://help.pricelabs.co/galleryDocuments/edbsn16eff4a60d24fd3ee97b492eb9f3c8027ccb2347fc446a221e6eb927add7103d964506886813f0c9b7900078d1bac150?inline=true)

  3. Repeat steps for all properties

3. Navigate to** Apps → Visit the App Center**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=h7soo3a4b66d73a77498f86af8eee6047d0f9)

4. Install and authorize PriceLabs to pull your information and process your data
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=h7soo95d2e498a2744a3988fc716d7b9bc3e5)
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=h7sooa84988b1d1e74d508e9d4c4211fb1863)

5. Once connected, your Smily listings will appear in your PriceLabs dashboard

## Step 3: Setting Up Necessary Customizations

A few customizations need to be set up in PriceLabs to be able to successfully sync with your Smily Account.

1. **Minimum Stay Restrictions
**
  1. Smily integration requires min-stay to be sent from PriceLabs. You can also setup advanced min-stay settings, or date specific min-stay settings - the instructions can be found in [**Setting Dynamic Minimum Stay Restrictions in PriceLabs**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)
  2. Smily applies **Minimum Stay Through**, meaning the highest **minimum stay requirement** within the selected booking period will apply and not the minimum stay upon check out. For example, if a guest wants to book **Feb 1 to Feb 3 (3 nights total)** but:

    1. **Feb 1** has a **2-night minimum stay**,

    2. **Feb 3** has a **5-night minimum stay**,

  3. Then the guest **must book at least 5 nights** because Smily enforces the highest **minimum stay requirement **across the selected dates. For more information on this, please check: [**Understanding the Difference Between Minimum Stay on Arrival and Minimum Stay Through**](http://help.pricelabs.co/portal/en/kb/articles/minimum-stay-on-arrival-vs-minimum-stay-through)

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

  1. Ensure that the nightly minimum set in Smily matches the minimum price set in PriceLabs. Otherwise, your PriceLabs rates will not sync to your channels.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your Smily account to verify updates

  1. Your PriceLabs rates will appear under **Rentals → Property → Rates** as shown below
![image](https://help.pricelabs.co/galleryDocuments/edbsnaff3c9fcaf9fe41595a5a115e83036470f02f2cfbf7d892726e2fb85403365ca0e230a62f95dc381a030a6918a2eca5c?inline=true)

## Additional Setup Options/Features Supported

### Length of Stay Pricing Adjustments

You can now set discounts or premiums based on the length of stay for Smily listings. This feature is available on request and you can reach out to us at [support@pricelabs.co](mailto:support@pricelabs.co) to enable this for your account.

Minimum and Maximum prices are **not supported** for **Length of Stay (LOS) pricing** in **Smily **at the moment. As a result, applying a **high discount or premium** through LOS pricing may cause the final rates to go **below your default minimum** or **above your default maximum** set at the listing level.**
****Verifying Length of Stay Pricing Adjustments in Smily**
1. Log in to your Smily account.

2. Navigate **Rentals ****→ ****Property ****→ ****Rates**

3. Under the Rate Rules section, you will see rules that says "**Stay at least *X number of* days**"
![image](https://help.pricelabs.co/galleryDocuments/edbsn5db86f07f6bdf2ba1d9fbaafa93412eaa55e7762a26534740fa6f8e3234f75bdaf8d3b8f19e89ab46ef4b2c44ea802c8?inline=true)
4. You will also see that Midterm Pricing is activated
![image](https://help.pricelabs.co/galleryDocuments/edbsnbb19ca8b93d3ae68c3e19676e4a29fb9e6b86706628b7c4907e43f3cecd3a91d0fea59128349bc05dd70adac1a973a5c?inline=true)

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Smily 
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Smily integration should run smoothly!
