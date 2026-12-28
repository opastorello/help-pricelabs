---
title: "How to Integrate PriceLabs with Stays.net"
permalink: "stays"
article_id: "388498000024025015"
source: "https://help.pricelabs.co/portal/en/kb/articles/stays"
category: "dynamic-pricing/integration/n-s"
updated: "2026-12-15"
created: "2020-11-30"
tags: "pms integration, stays, stays net, net"
---

# How to Integrate PriceLabs with Stays.net

PriceLabs can send** daily rates, minimum stay requirements, length of stay pricing, and check-in/check-out restrictions** to Stays.net listings for up to** 540 days **in advance**.
**

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.**
**
### **Before You Start
**

1. For customers using the Stay.net **basic pricing model**, PriceLabs can only update **daily rates** for your listings.

2. **Minimum stay and check-in/out restrictions must be set in PriceLabs**—otherwise, sync will fail. Please see:

  1. [Setting Dynamic Minimum Stay Restrictions in PriceLabs](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)

  2. [Check-in & Check-out feature
](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature)

3. **Set up a base rate in the Stays Calendar** to ensure prices and rate plans update properly.

4. When adding new listings, the listings must be connected to Stays first. Please follow **[Step 3: Connect the listing in Stays.net](https://help.pricelabs.co/portal/en/kb/articles/stays#Step_3_Connect_the_listing_in_Staysnet)**.

5. If there is a clone listing and you hid the availability of the clone listing in Stays, then the **API won't give PriceLabs the availability information of the clone listing**. This can result in in incorrect occupancy in PriceLabs. To address this, please see [**Show Hidden Listings**](https://help.pricelabs.co/portal/en/kb/articles/stays#Show_Hidden_Listings).

6. Seasonal Length of Stay Adjustments can be applied using [Pricing Profiles](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations-profiles).

## **Step 1: Enable the PriceLabs App in Stays.net**

1. Log in to **Stays.net** and go to the **App Center** from the main menu.
2. Select **PriceLabs** and activate the connection.
3. Scroll to the **App Keys **section to view your **Authorization Credentials** (Stays.net Login ID and Password) and click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0dc5b9f54ef4a5a937a37c52deec5d6791e2a0b0253a24fa7fad2bf457917b72d2ede3b1eebd5ea7ae0e5bd731d0fecc?inline=true)

## **Step 2: Find Your Stays.net ID**

1. Click on your name in the **Stays.net dashboard**.
2. Locate your **Stays.net ID**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8bf1e2076175501e5b60cc4bafbb085297259373d772b2c58423bf838f3aaa86b30400eece06c17168bd1f7582580791?inline=true)

## **Step 3: Connect the listing in Stays.net
**

1. Click **Dashboard de Channel Managers**.

2. Across **Site Stays**, click **Details**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn59f170af42071a15bbc1fef47e3821b9c13d8643bf6eed6764e266959a01a420ef8e5ca85d338356277f7266335917de?inline=true)
3. Select the listing you wish to connect and click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsned7e098eb8b6d1b2bdef23a2454fcf670f7cf1db62aefdf86ec16b2fe6e0086b778c5bf9befd5e7c175c04cfc25245c2?inline=true)

## **Step 4: Connect Stays.net to PriceLabs****
**

1. Log in to **PriceLabs**.
2. Click **"+ Add/Reconnect Listings"** on the dashboard.
3. Select **"Stays"** from the drop-down menu.
4. Enter the **credentials** from the Stays.net App Center along with your **Stays.net ID**.
5. Click **"Connect"** to import your listings.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb73bdc388072741e76a4655f0a2195341eaa52e96864ba71a2818cb0925b138cd5b87caf19c003c2ca77a14b652c37df?inline=true)

## **Step 4: Configure Minimum Stay Settings in Stays.net**

**(This step is mandatory. Otherwise, rates will not properly reflect in Stays.net)**

For PriceLabs minimum stay settings to work correctly, Stays.net must have the same minimum stay settings. For example, if a property has a **2-night minimum stay** and a **3-night minimum on special dates**, these must also be configured in Stays first too.

1. In Stays, go to **Settings**.
![image](https://help.pricelabs.co/galleryDocuments/edbsne803ea987598c64c0841638cd7428a3e42b2ba29ce58a6e940633911ecb304d7c113933cfc0ed4e6c1ea4015a8f21ec9?inline=true)

2. Navigate to **General Settings** → **Pricing 
**
3. Select **Pricing Per Night **→ **Common Rate Plans**

4. Adjust the rate plan on your system to match the **minimum stay settings** already set on the PriceLabs dashboard. This way, the information will be aligned across both platforms.
5. Click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn16eff4a60d24fd3ee97b492eb9f3c802d29aa029490cfcfa25557f6912cfc960e02ec8775add52c9f4f98e39276fa061?inline=true)

Watch this guide on setting up **Common Rate Plans**

## **Step 5: **Reviewing & Setting Up Your PriceLabs account

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Ensure that you set up:

  1. [**Setting Dynamic Minimum Stay Restrictions in PriceLabs
**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights)
    1. Head over to your **P**[**ricing Dashboard**](https://app.pricelabs.co/pricing) → **Review Prices** on the listing.

    2. Once on the Pricing Calendar, click the "Edit" button on the Customizations panel.

    3. Go to the Stay Restriction tab → **Minimum Stay Settings.**
    4. Enable the toggle for **Minimum Stay Settings.
**
    5. Ensure that you enter the **same minimum stay you set up in Stays in Step 4** and click **Save**.
**![image](https://help.pricelabs.co/galleryDocuments/edbsna735327b7bd3b0dab2cc9dad648844d4c99c40bd64f45476a70d9a08dcb7c520b4eb5ea27f6f5f7ee3676f1ced2a1578?inline=true)**

  2. [**Check-in & Check-out feature
**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature)
    1. From the Pricing Calendar page again, click the "Edit" button on the Customizations panel.
    2. Click the **Stay Restrictions** section, select **Check In/Check Out**.

    3. Enable the toggle for **Check In/Check Out**.
    4. Under **Allow Check-In On**, select the days you want to permit check-ins.

    5. Under **Allow Check-Out On**, choose the days you want to allow check-outs.

    6. Click **Save Changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn17ef1c4291e97133036ab81e5b68dde03fc6d118ad6160ea0b9479d4887f6925f031dc90d5b8d9ccc4175153f760b016?inline=true)
      1. **IMPORTANT NOTES:**

      2. Check-in & Check-out can be set up in the listing level as shown above but it can also be set up in the group or account level if you have many listings. Please check [here for the steps](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices#Available_Options_GroupAccount_Level:~:text=click%20Save.-,Available%20Options%20(Group/Account%20Level),-PriceLabs%20Determined%3A) to set it up in the group or account level.
      3. If you want to set all days open for Check-in & Check-out, still toggle Check-in & Check-out ON and tick all the days. 

3. Review your pricing and settings in PriceLabs.

4. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

5. Check your Stays.net account to verify updates

Once synced, check your **Stays.net General Calendar** to see PriceLabs rates, additional bands for different stay requirements, and check-in/check-out restrictions.
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=cssh047954de30253417c88210f3eb4711042)

## **Configuring Stay Requirements Based on Stays.net Pricing Model**

### **Advanced Pricing Model**

If you're using the **Advanced Pricing Model**, make sure the **"Minimum Stay Settings" **toggle in PriceLabs is turned ON.

1. The **minimum stay settings** in PriceLabs will work with the **Length of Stay pricing model** in either **PriceLabs** or **Stays.net**.
2. Length of Stay discounts will apply for stays **up to 14 nights**.
3. If a pricing model starts at **4 nights** in Stays.net, PriceLabs can allow shorter or longer stays dynamically.
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=njtjyf48a9a51ee4f4e65af9bdef9673be685)
4. We can allow shorter and more extended stays with the dynamic minimum stays and of stay sent from PriceLabs. 
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=njtjycbbb4056dea74630ab5bc04f14484054)

### **Basic Pricing Model**

We **highly recommend switching to the Advanced Pricing Model**, as minimum stay settings do not fully sync with Stays.net when using the Basic Pricing Model.

1. If staying with the Basic Pricing Model, ensure the  **"Minimum Stay Settings" **toggle in PriceLabs is ON.
2. However, the **stay requirement will still be based on Stays.net rate plans **in Stays.

3. Example:

  1. If the minimum stay in PriceLabs is set to **1 night**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn17ef1c4291e97133036ab81e5b68dde0cc40e5833ae69b7e0e329486ba3efe0f3268d9c9ae521c40b877a51db973b60e?inline=true)
  2. But Stays.net has a **2-night minimum**. Then, the **final minimum stay will be 2 nights**.
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=njtjye698398741ba4a5ab570d192d6c4c473)
  3. The PriceLabs daily rates will appear on the Stays.net calendar adjusted for any discount set for that stay length in the rate plans for that property.
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=njtjyf07793c9a0dd4db38e325c98eabd98a6)

## **Setting Up Length of Stay Pricing**

If you've configured **Length of Stay premiums or discounts** in PriceLabs, you **must match the same number of nights** in Stays.net.

You can follow this guide on setting up [**Length of Stay Pricing Adjustments**](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing) in PriceLabs.
### To Set Length of Stay in Stays.net:

1. Navigate to **General Settings > Pricing > Pricing Per Night > Common Rate Plans**.
2. Configure the **same number of nights** as in PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsnaff3c9fcaf9fe41595a5a115e830364775606ada0ac91afe83b504efe1fd770b6d0c627e08eeec4b36877e9dfaeb6d58?inline=true)

NOTE: If Stays.net does not have the same Length of Stay settings as PriceLabs, those nights will not receive Length of Stay premiums or discounts from PriceLabs.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Stays.net
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. [More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.).

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
### Show Hidden Listings

1. Access the page of your [Multi Listing Location](https://academy.stays.net/en/support/solutions/articles/36000229907-how-to-register-a-multi-unit-listing-)
2. Click on the hidden listings
3. Find the listing you want to change and click on the "eye" icon;
![image](https://help.pricelabs.co/galleryDocuments/edbsn05abbfe5a1cdbd6ad88f39328ffc5f0ecb8116fc6b8c9fcbf6c8199f29398c4a394ec7407e23d60acc6bc8904fd04f2c?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Stays.net integration should run smoothly!
