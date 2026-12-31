---
title: "How to Integrate PriceLabs with Streamline"
permalink: "streamline"
article_id: "388498000006733091"
source: "https://help.pricelabs.co/portal/en/kb/articles/streamline"
category: "dynamic-pricing/integration/n-s"
updated: "2026-12-30"
created: "2019-08-01"
tags: "streamline, streamlinevrs"
---

# How to Integrate PriceLabs with Streamline

PriceLabs can send **daily rates**, **minimum stay requirements and length of stay pricing** to Streamline listings for up to **720 days **in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Tokens expire every 3 months**, so keep an eye on your inbox for an email with your **new Token and Token Key**. This is required when adding more listings.

2. You are **not required to sync all listings** from your Streamline account with PriceLabs. **However**, once Streamline enables yielding for your account, you will **no longer be able to edit Rate Tape charts** for all listings directly in Streamline. Listings that are **not synced with PriceLabs** will continue to use their **existing daily rates**. To make changes to those rates for these listings, you’ll need to use **seasonal pricing** in Streamline.

3. **Streamline **only **imports listing with renting type "RENTING"**. Hence, if a listing has renting type "NON-RENTING" then those listings will not be imported.

4. Streamline Length of Stay is applicable **only** for the **Y-STD Rate. **Do not add/update the Rate type in the Length of Stay Map in Streamline. If a your Airbnb, Vrbo or Booking.com rates use a different rate type, including one that copies Y-STD, you may get the nightly price but not the LOS adjustment. Direct and OTA prices won't match, so you should check which rate type each channel uses before turning LOS on. For more information, please see below [Length of Stay Pricing (LOS)](https://help.pricelabs.co/portal/en/kb/articles/streamline#Length_of_Stay_Pricing_LOS)

5. Streamline Length of Stay is applicable only for a maximum **90 night stay**. This is a limitation in Streamline.

## Step 1: Prepare Your Streamline Account

1. Reach out to [integrations@streamlinevrs.com](mailto:integrations@streamlinevrs.com) to **enable yielding for your account**. 
2. Once yielding is enabled, log in to your Streamline account.

3. Set up seasons for all your listings in Streamline. As per Streamline,** dates without a defined season cannot be updated or sold; please ensure all dates you want bookable have seasons set.**
4. Ensure that the correct location coordinates are set for all properties you wish to import to PriceLabs

  1. Navigate to the **Configuration page** then click on **Edit **for you property

![image](https://help.pricelabs.co/galleryDocuments/edbsnf0dfe88821f8b99508e5fa0033dc4afb4fd020f5b096b0f2ccbf99e412570b9eead6442393b60f1430c8b464ce1c7942?inline=true)

  2. Navigate to **Unit Details → House Details** and ensure the latitude and longitude are set correctly

![image](https://help.pricelabs.co/galleryDocuments/edbsn8bf1e2076175501e5b60cc4bafbb08524de19dc0667b19ed9432fb3c68f748d72109c4c4d36c24a734f19865dc282b87?inline=true)

If the coordinates are missing, check this [guide on how to fetch your listing's coordinates](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs)
  3. Repeat steps for all properties you wish to import to PriceLabs

5. Access your property and navigate to **Unit Details → House Details**

  1. Locate **Property: Lock Length of Stay**, then ensure that you set it to **NO.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8163c3c0e27e73d3d3fabcc888a5a262549ea5b93d00d762deb469fec2093fa1f61c9ad9157a9bb5a34a1193e0b22d75?inline=true)

**

6. Navigate to the **Streamline Dashboard → Third Party Integrations → Self Service Onboarding**

![image](https://help.pricelabs.co/galleryDocuments/edbsnf6ed8e4fab3eecdd893577706bd579f6eaecced3f237b43553c4695ad4ce9aa9603895388f5904838eb43890c07615f2?inline=true)

7. Locate PriceLabs and follow the prompts to sign terms and receive your tokens.

![image](https://help.pricelabs.co/galleryDocuments/edbsn1991e81c3e1997a9017d95b261a42f9a23f56843a22978433f3546eb6764c8b758d842205808b41b7086796d94c38fee?inline=true)

## Step 2: Assign PriceLabs as the Correct Pricing Partner in Streamline

1. From Main Menu, Go to "**Tools**" and then go to the list of your **Active/Renting units**.

2. Then, open each unit and stay under the "**Unit Details**" tab.

  1. The system should load the "**House Details**" tab automatically, but if it doesnt, then CLICK on the
"**House Details**" tab.

  2. CHECKMARK "**Advanced Settings**" box, if not already selected. 

3. Then scroll down towards towards "**Seasons/Price/Tax Settings section**". 

  1. Under this section, you will find a field called "**Pricing Partner**". This is where you select PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn803fff344c41a5effa1c892f0ed3e8b803bb326821e8b47371527924daa7e71b73e40c76086685d22d0f80436feb5207?inline=true)

Note: If you have multiple listings, you can also update the Pricing Partner in bulk. For more details, please see Bulk Update of Pricing Partner section below.
## Step 3: Connecting Streamline to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Streamline **from the dropdown.

4. Enter your **Streamline**** Token** **Key **and **Token Secret** then click **Connect
**
![image](https://help.pricelabs.co/galleryDocuments/edbsn8bf1e2076175501e5b60cc4bafbb08528dd6e80ff15ce982b0c2cdc20aed081df196387bb6211af7656431b385539c93?inline=true)

5. Once connected, your Streamline listings will appear in your PriceLabs dashboard

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Streamline account to verify updates

  1. To view your PriceLabs **rates
** and **minimum stay requirements**, navigate to **Tools → Pricing Tape Chart**, they will appear under the **Y-STD rate type** as shown below:

![image](https://help.pricelabs.co/galleryDocuments/edbsn8a31e16922f1fd9638d4e7011be5567033108012ebd63b0ede5225e619f1aa5cea39796e77bc7b126af34c4ffd4039ef?inline=true)

## Additional Setup Options/Features Supported

### Length of Stay Pricing (LOS)

If you are an **existing PriceLabs user** confirm if Length Of Stay is enabled within Streamline:

1. If yes, then you can setup LOS pricing in PriceLabs and sync the premium/discounts value.

2. If no, you should reach out to Streamline support to enable the LOS functionality. Once enabled in Streamline, you can setup LOS pricing in PriceLabs and sync the premium/discount value. 

If you are a **new PriceLabs user **and an existing Streamline user:**
**
1. Reach out to Streamline support to enable the LOS functionality for PriceLabs. This is required, even if you were already using LOS in Streamline.

2. Once enabled in Streamline, you can setup LOS pricing in PriceLabs and sync the premium/discounts value.
If you are a **new user **that has signed up using the** ****sign-up via Self-Service Onboading** in Streamline:

1. Reach out to Streamline support to enable the LOS functionality.

2. Once enabled in Streamline, you can setup LOS pricing in PriceLabs and sync the premium/discounts value.

### **How to Apply LOS in PriceLabs**

Refer to the Article here for details: [https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing
](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing)
Once the discounts/premiums are setup in PriceLabs and the Price Sync is done either manual or automatic, the discounts/premiums will either create an LOS Map or existing LOS Map.

The maximum applicable stay is for **90 nights (as per Streamline documentation)**. 

### How to Disable an LOS Map in Streamline

1. Navigation: Tools → Length of Stay Map

2. Navigate to Tools → Length of Stay Map in Streamline.

3. You will see a list of LOS maps created by PriceLabs.

4. Find the LOS map you want to disable and go to the Action tab.

5. Click the Disable option.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf470567999a93db3ef5ecc965334f95a20066be8a11933c3a0c7d182dddf4d086de8082d2913960df2ad8513e2aa7340?inline=true)

6. Streamline will prompt you to enter your password.

7. Enter your password to confirm.
![image](https://help.pricelabs.co/galleryDocuments/edbsn718d47dcbb4e055800963329be480cbbe0636e72a1538277f03d69cd7791499e7c0f786afdc2f82881503005ab48e2af?inline=true)

8. Once confirmed, the LOS map will be disabled in Streamline.

### View the LOS Map in Streamline

1. Navigation: Tools > Length of Stay Map
![image](https://help.pricelabs.co/galleryDocuments/edbsn37ba2000adf7eed7cfddbbaa225c12a470c6aa65f80186a20b22db87c0855ceb14b8ca180b670adad4498c03c6cccfd0?inline=true)
2. **You should see:**

•  
Map name starting with [PL].

•  
The night values and
percentage adjustments sent from PriceLabs.

•  
The date range(s) for those
adjustments.

•  
Rate types (**only Y-STD**) linked to the
map. **Do not **update the rate type because it will be replaced on the next sync with Y-STD rate.
![image](https://help.pricelabs.co/galleryDocuments/edbsn718d47dcbb4e055800963329be480cbbd8bcd3d1ce60853a14ae165fac4d7dbb691add667234c0f2b64e04d9f38c3a2f?inline=true)

**Quotes and Bookings**

When you create a quote or booking in
Streamline, the LOS adjustment is applied on top of the nightly Y-STD rate for
that stay length. Check a 1-night quote and a 7-night quote for the same dates
to confirm the percentages are working.

### Applying Extended Stay Pricing in Streamline

**Streamline and PriceLabs** work together to provide smart dynamic pricing while still allowing you to offer **weekly and monthly discounts** to guests booking longer stays.

To set up these discounts in **Streamline**:

1. Go to the **unit-level settings**.
2. Open the **Distribution Channel Settings** tab.
3. Enter your **weekly or monthly discount percentage**.

**How it works:**

Streamline calculates weekly rates by averaging the nightly rates for each day of the week:

>

(Sun + Mon + Tues + Wed + Thur + Fri + Sat) ÷ 7 = New Daily Rate

New Daily Rate × 7 = Weekly Rate

Your **weekly or monthly discount** is then applied to this calculated total, resulting in a discounted extended-stay rate for the guest.

To apply weekly and/or monthly pricing in **Streamline**, you can:

1. **Select the weekly and/or monthly pricing options at the property level.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf09dcbc760f33254e38e5c30b72d9966931c583cc7a2f406e7f683883f3e83aeedd1c954f90311f73a9e5f2a24a44d5b?inline=true)

**
2. **Enable the same options at the seasonal level** to ensure the discounts apply correctly during the selected seasons.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7065470a3ad9c90b10dca9039f034e3fe74e0924665de0e4bed6cb0901d2b2e6dcff1d3d27074967f5473cd337ec6ef0?inline=true)

### Bulk Update for Pricing Partner

If you do not see **Bulk Update** under **Tools **> **Vacation Rentals** (Under the search filters and next to "Add
Vacation Rental" button), you will need to enable it.

**To enable the Bulk Update Tool**

1. Go into **Tools**

2. Under **Configuration Settings** click on Company Variables Settings 

3. Click on **Property tab**

4. Search for variable **Property: Bulk Update Tool: Enable**

5. Toggle to **YES**

6. Once the feature is enabled you will need to enable it at the user level for those that will have access: 

  1. Edit the User that you would like to have access under **Tools**> **Users/Owners** > Select appropriate user
group to locate user (Such as admin or superuser)

  2. Under the **User Details** tab switch **Allow Unit Bulk Updates to YES
**

**To use the Bulk Update Tool**

1. Select **Bulk Update** under **Tools**>**Vacation Rentals**. Choose **Properties**: Choose the properties on which
you wish to perform bulk operations by selecting the checkbox to the left of the property name 
![image](https://help.pricelabs.co/galleryDocuments/edbsn03661003af7f2958435f19faec06eba0846a766abd5e53b41177fcc5e83109fcf58f3ed92d6991edd3bc4467d68406aa?inline=true)
2. Choose the bulk action(s) you wish to perform on the selected unit. In this case, select **Pricing Partner **and set** PriceLabs**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn871a79ca152cf4f0c40a7a6dc8e2ac41fc09070006314436eaeb288315c7c83883f567eece8461672adc827ddb9794c4?inline=true)
3. The table below summarizes the changes you are about to make. Once you have made all
selections, select **Confirm**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfc4869be3488ae2689ab4f0c00575840d21c05f64805f1c33832046ce7a2ec731f9d649660c346340f066b5c2f7f7fd5?inline=true)

### Turning Off Length Of Stay

1. Turning Length of Stay off in PriceLabs does not remove the LOS maps already in Streamline. They stay active and keep changing prices until they're turned off in Streamline.

2. To fully turn off Length of Stay: turn it off in PriceLabs first, then deactivate every map with "PriceLabsLOSMap_" in the name in Streamline, or ask Streamline support to do it. PriceLabs can't do this through the API, and Streamline support says maps have to be deactivated one at a time.

3. It's safe to deactivate the maps once LOS is off. PriceLabs won't recreate them, and nightly rates keep syncing.

## How PriceLabs sends length-
of-stay discounts to Streamline

### Overview
PriceLabs sends length-of-stay (LOS) discounts and minimum stay to Streamline as intervals. An interval is a date range that shares the same LOS discounts and the same minimum stay. Streamline stores those intervals on the listing’s LOS map.

Streamline accepts a maximum of 90 intervals per LOS map. PriceLabs sends the first 90 intervals (earliest dates) for all Streamline listings. Any intervals after that are not sent due to the maximum interval value.
### How PriceLabs builds intervals
PriceLabs reviews each date on the listing calendar and looks at:
1. The LOS discount table for that date (for example, 1-night, 7-night, and 30-night discounts).
2. The minimum stay for that date.
Consecutive dates are merged into one interval when:
- the dates are next to each other (no gap), and
- the LOS discounts are the same, and
- the minimum stay is the same.
If LOS discounts or minimum stay change, PriceLabs starts a new interval. A single date can be its own interval (start date and end date are the same).
### Example
Setup
- LOS discounts stay the same for the whole period.
- Minimum stay is 1 night Sunday–Thursday.
- Minimum stay is 2 nights Friday–Saturday.
Result

| Dates | Minimum stay | Interval |
|---|---|---|
| Sunday–Thursday | 1 night | Interval 1 |
| Friday–Saturday | 2 nights | Interval 2 |

That pattern repeats every week, so you get two intervals per week, even though the LOS discounts did not change. The weekend interval exists because minimum stay changed.

On Friday and Saturday, PriceLabs also tells Streamline a 1-night booking is not allowed.If minimum stay is 1 night every day and LOS discounts never change, those dates become one interval.
### What PriceLabs sends for each interval
For each interval, PriceLabs sends:
- Start date and end date
- LOS percent values for stay lengths 1 through 90 nights
Rules for those values:
- The LOS discount you set is used until the next LOS night you configured.
- If there is no extra discount, Streamline receives “no change.”
- Stay lengths shorter than PriceLabs minimum stay are sent as 0 (not bookable).

###  The 90-interval limit
Streamline allows 1 to 90 date ranges on one LOS map. If PriceLabs builds more than 90 intervals, only the first 90 are sent.This limit applies to all users.The limit is 90 intervals, not 90 calendar days. One interval can be one day or many days.Settings that create many intervals include:
- Weekend vs weekday minimum stay (about two intervals per week)
- Minimum stay that changes often (holidays, events)
- LOS discounts that change by date

### Common questions
Q1. Why does Streamline show many short LOS seasons when my LOS discounts look the same?Ans: Minimum stay (or a gap in dates) split the calendar into extra intervals.Q2. Why is the 1-night discount missing on Friday and Saturday?Ans: Minimum stay is 2 nights. PriceLabs is blocking 1-night stays.Q3. Why did later dates not get the new LOS discounts?Ans: Those dates were after interval 90. Only the first 90 intervals sync.Q4. Can we send another 90 intervals in a second update?Ans: No. The second update replaces the LOS map. It does not add to the first 90.

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through Streamline
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Streamline integration should run smoothly!
