---
title: "How to Integrate PriceLabs with Booking.com"
permalink: "how-to-integrate-pricelabs-with-booking"
article_id: "388498000338400335"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-booking"
category: "dynamic-pricing/integration/a-f"
updated: "2026-10-26"
created: "2025-06-04"
---

# How to Integrate PriceLabs with Booking.com

PriceLabs can send **daily rates**, **minimum stay requirements**, and **check-in & check-out restrictions** to Booking.com for up to **720 days **in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Disconnect PMS/Channel Manager:** If you’ve used a Property Management System (PMS) or Channel Manager before, make sure it's no longer connected to your Booking.com account. Check this on Booking.com under **Account → Connectivity Provider**. You may either Disconnect or Switch providers in order to add PriceLabs as your connectivity provider.

2. **Integrate with PMS, Not Booking.com:**If you're still using a PMS or Channel Manager, integrate PriceLabs with your PMS, not directly with Booking.com. Data will flow from PriceLabs → PMS → Booking.com/other channels.

3. **Pricing Window is Only 1 Year by Default: **You can request to get pricing **720 days in advance** by reaching out to support@pricelabs.co.
4. **Ensure Listings are Active:** The listings you want to connect must be live and bookable on Booking.com. Listings that are not active or are unpublished, have no availability, or are newly created cannot be imported into PriceLabs.

5. **Historical Reservations Updates: **Booking.com API only sends historical reservations updates for the past 15 days. This means only booking, changes, or cancellations made in the last 15 days are seen in **Portfolio Analytics**.

6. **Calendar Sync:** If your Booking.com account is connected to iCal or other external calendar, please set up your iCal integration again after connecting your Booking.com to PriceLabs as it may get disconnected.

7. PriceLabs cannot fetch reservations associated with child rate plans or 'non-XML' rate plans via API. To ensure these reservations sync correctly, please ensure all relevant rate plans are configured as XML-enabled in Booking.com.
![image](https://help.pricelabs.co/galleryDocuments/edbsnbb81fa908441912530fa1bcb130daf167b64171fc396f0eb34b31b01fa0470c53436029e0b306e820e90460477924d3d?inline=true)

## Step 1a: Add PriceLabs as your Connectivity Provider

If you have **multiple properties in a single Booking.com account**, you can skip Step 1a and **follow ****Step 1b** instead.
1. Log in to your Booking.com account.
  1. If connecting multiple Booking.com accounts, sign out of the first account and log in to the second before proceeding.

2. Click on Account **→ Connectivity Provider                                                                                                            ![image](https://help.pricelabs.co/galleryDocuments/edbsn79ea63175a3d38de4ed627ae7421b1278256e2abe893e83b8fcaeb883f55e9bf43d46368b7a119cec4763b212cd54274?inline=true)

**
3. If you are already connected to another connectivity provider, you could either Disconnect before adding PriceLabs as the new connectivity provider OR you could directly click on Switch Providers.                                                                    ![image](https://help.pricelabs.co/galleryDocuments/edbsn20eaf92321f3d5243a8a441540a146a9878ccef4caebf249bb7bf377d92448f1eb2a610f17bda2c2c8fcf0c40484d03d?inline=true)

4. Search for PriceLabs                                                                                                     ![image](https://help.pricelabs.co/galleryDocuments/edbsn74feb37a24dddd42d60aa1853b6b2474b649c921cf6019c19d7b0f61bf42d6365e5a87038e54c6f28509ca32ce4f2aec?inline=true)

5. Allow permissions to the displayed scopes by selecting all the checkboxes and click on Connect ![image](https://help.pricelabs.co/galleryDocuments/edbsn01e541cb1cb050d15490cb05658547f8143f3ed019eb9341d106c870c4f62b268a0a1a3efea4826566fe0092f6d278e7?inline=true)

**Note: Please ensure that you check all 3.** If any one of these is not selected, then the sync will not work. 
  1. Rates and Availability: PriceLabs use this scope to pull in the latest rates and availability and to update rates and restrictions for connected Booking.com listings

  2.  Reservations: PriceLabs will use this scope to pull in reservations data for Booking.com connected listings with information like total cost, rental revenue, etc.

  3. Content: PriceLabs will use this scope to only read basic property information including location, currency and bedroom count but **not **to modify or delete any content information for any Booking.com listing.

    1. If any of the above scopes are deselected during this process, then it may lead to failed Syncs and Save and Refreshes.

6. Now PriceLabs is the connectivity provider in your Booking.com account. You may now proceed to the next steps.

## Step 1b: Add PriceLabs as your Connectivity Provider (for bulk listings only)

**Note:** Only follow this step if you have multiple listings and skipped Step 1a. Otherwise, proceed to Step 2.
1. Log in to your Booking.com account.

2. Go to **Bulk editing**.

3. Click **Manage connectivity provider**.

4. Select the properties you want to connect.

5. Choose **PriceLabs** as the connectivity provider.

6. Submit/confirm the **bulk connection request**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc159dec299e131e7be651cbe74d1d5da9de1c66b3365f9d4b5ef964e6564ed8c5ba4091b4ba8537bd222641854ffefb9?inline=true)

## Step 2: Connecting Booking.com to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**Airbnb/Booking.com/Houfy/Vrbo**" and choose **Booking.com** from the dropdown.

4. If you have added PriceLabs as your connectivity provider in Booking.com, then select Yes. ![image](https://help.pricelabs.co/galleryDocuments/edbsnb94c415849450ff223e1a77654349ac1336521b27dc7bcd70e93ef97379521e7e3d24c5c6fbeed65e02444b1c7421fc9?inline=true)

5. Provide your Booking.com Property ID/Hotel ID. It can be located in your Booking.com account as shown in the image
![image](https://help.pricelabs.co/galleryDocuments/edbsn3c7fa05747e323b132f7dc115bdb7fa0bb3d8896c4f12cc97c46565af5a9ad805067718b9f31dbf264ab982c41426914?inline=true)

6. Click on Connect
7. Once connected, your Booking.com listings will appear in your PriceLabs dashboard. Please note that each room type of your hotel is imported as a listing in PriceLabs.

## Step 3: Reviewing & Syncing Prices

1. Follow the [**Getting Started**](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide) guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable** Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your Booking.com account to verify updates:

  1. Your PriceLabs rates will appear on the Booking.com calendar as shown below:
![image](https://help.pricelabs.co/galleryDocuments/edbsn8a0c9d70b2cd71d1c6c708a3ecfd3053b9eef61cd66d0eb24d40753d9024c657a140e19f70ecbb569bf610e56007b63d?inline=true)

  2. Your minimum stay & check-in check-out rules will appear in the same calendar  as shown below:
![image](https://help.pricelabs.co/galleryDocuments/edbsn6edc765432073169f95de91f0853e3c95a0d9fa5431d4900d059919072bfca8ecbacacf02860337356aa10f626b3af06?inline=true)

## Mapping Listings

To **avoid double billing**, map your listings across channels by following **[our mapping guide](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings#How_to_Map_Listings)**. If you're using PriceLabs' estimated base price, set a base price for the parent listing, as estimated prices don’t transfer to child listings.

### Syncing PriceLabs with other channels e.g. Airbnb and Vrbo

If you're connecting Booking.com and other channels like Airbnb, Vrbo and Houfy to PriceLabs, calendars won't sync between them. To block booked dates across platforms, set up an **iCal connection** between Booking.com and Airbnb. Check our **[blog for a step-by-step guide](https://help.pricelabs.co/portal/en/kb/articles/how-to-sync-your-airbnb-and-booking-com-calendars#What_is_Double_Booking)**.

### Pricing Offset

Once mapped, use the **pricing offset** to adjust for commission differences. Set your **pricing offset customization** and **check-in/out restrictions** for **Booking.com at the account level** from the **Customizations Page** to apply the settings to all listings at once.

Important:
Kindly note that PriceLabs can update only per room pricing and not per guest pricing.
By default, PriceLabs will update both min-stay arrival and min-stay through in Booking.com. If you wish to update only one of them from PriceLabs, please reach out to our support.

## Rate Plan Offset Adjustments

PriceLabs can update all rate plans in Booking.com which are of Standard type for a given property. A **default rate plan** is required for your Booking.com property. This is the rate plan whose prices will appear in your PriceLabs calendar for the property. If you'd like to view prices for any other rate plan, simply change the default rate plan. Upon the first import of a property, the first-rate plan will be set as the default. There should be at least one standard rate plan set up for your property in Booking.com
### Changing and Reviewing the Default Rate Plan

1. Access your listing's **Pricing Calendar**

2. On the right-side panel, locate "**Rate Plan Customization**" and click the "**eye**" icon to access the customization screen
![image](https://help.pricelabs.co/galleryDocuments/edbsn4f2c09e29e64584085517eb8523a2b23b8162819e8a43b64f60d300d1e4bca4f6bb55071974fd5c0e2d89535397cbb8c?inline=true)
3. In the customization screen, you can select a different default rate plan and apply adjustments. These adjustments can be set as a **fixed amount** or **percentage **to the rate plans. There are 3 options under '**Update Type**':

  1. **Price **and Restrictions: Updates both the price and restrictions for the rate plan.

  2. **Price**: Updates only the daily price.

  3. **None**: Skips the rate plan entirely.
![image](https://help.pricelabs.co/galleryDocuments/edbsnec7ff24f9ac681183f0d063e75e1923a4ae6af6195ab5140af221d5196c3876f089773873724dc0e9ed33e7dd88a5152?inline=true)

4. Click "**Save Rate Plans**" to save and apply your changes.

## How to set extra guest fees for your Booking.com listings

You can define the extra guest fees for your connected listings directly in Booking.com. Kindly follow the below steps to do so:

1. Navigate to the Pricing per guest menu in your Booking.com account                                                         ![image](https://help.pricelabs.co/galleryDocuments/edbsnbbba81aadeb3dd8a5aca07bc9fad6b3283faf7d6ab1576f905b532ed039b03c86d1bc1a5fc24df93bb3f71189bb924f0?inline=true)
2. Select the property/room type you wish to update the pricing per guest   ![image](https://help.pricelabs.co/galleryDocuments/edbsnd68cfa246a1a14aa2e472e076c98caca0ed3f648842c136a2fac333a69857bf1b5b20159e2d8fa82dcf4c39a91a925d0?inline=true)
3. Enter the Base occupancy of the rate plan. PriceLabs prices will be applied for the base occupancy you select here.

4. Proceed to set the extra cost you wish to set up for higher occupancies and any reduced pricing for lower occupancies as shown ![image](https://help.pricelabs.co/galleryDocuments/edbsnf0b496bc72b69dfb0f80db33cdf9b906998e0c82fab32dff69c32518658e4047fcbc438d6407c03d05a968533cd8f292?inline=true)
5. Click on Save changes to apply these extra person fees for the selected rate plan                                                                                                                   ![image](https://help.pricelabs.co/galleryDocuments/edbsn8d5f1f29bd3ecfc8f9b4895a2e7dbae3e80eec686d3fe0af5d1dc0936fb7fa190b4c02e87ad16f0b2c495ac9e1e4d9ce?inline=true)

## Troubleshooting Common Issues

### Booking.com Monthly View
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
### Booking.com Delta Push Implementation

To reduce API calls and ensure smooth integration with Booking.com, we use Delta Push. With this process, **rates are only updated if the new calculated rate differs by ******$5 or more****** from the last pushed rate****.
****
**For example:

- **Jan 1:** Price for **Jan 5** is **$100**.
- **Jan 2:** New calculated price for **Jan 5** is **$104** → No update (difference is less than $5).
- **Jan 3:** New calculated price for **Jan 5** is **$108** → Update pushed (difference is $8).

This helps prevent unnecessary updates while keeping pricing accurate.

### **Error: Missing Standard Rate Plan**

In order to import your Booking.com listings in PriceLabs, it is crucial to define at least one Standard rate for each of the listings. If you don't already have a standard rate for any of your listings, Please follow these steps to create a Standard Rate Plan in Booking.com:

1. Navigate to 'Rate plans' under 'Rates & Availability' menu:
![image](https://help.pricelabs.co/galleryDocuments/edbsn4f5ac623f4914282d68d227049d2465ef41d68c43850598cdd06c78d315a70bc100ba947ffe78e7b669fd97c84537cc9?inline=true)
2. Click on 'Add new rate plan' 
![image](https://help.pricelabs.co/galleryDocuments/edbsn4f5ac623f4914282d68d227049d2465e2cf8591147a62dd935e08da872e3c783ad689627ce4cd21a92cb5ef67dc5b333?inline=true)
3. Click on 'Add rate plan' under 'Custom plan' 
![image](https://help.pricelabs.co/galleryDocuments/edbsn1c0380317146663d87f1cac240c113c66935955363c3ed89a53d4bab4b12e5ce31633a78702d69c88279eed310b26cf9?inline=true)
4. Update all the information for the new rate plan while selecting the option 'Set up as a new rate plan' for the following
![image](https://help.pricelabs.co/galleryDocuments/edbsn2be3d2ef40cbc6aa93ae27a61c6053259071a4f3445611698abfab46096107230308457dacf8b6ed4511b47b705a0066?inline=true)
5. Select the room types this rate plan should be applied to and name this rate plan, then click on 'Review'
![image](https://help.pricelabs.co/galleryDocuments/edbsn1c0380317146663d87f1cac240c113c696860422f18519a53a51f323fa2ddc283dcdc6a575e4ecb7b8f29c4f837b5311?inline=true)
6. Finally, review all the details and click on 'Activate rate plan' 
![image](https://help.pricelabs.co/galleryDocuments/edbsn2be3d2ef40cbc6aa93ae27a61c605325aa27b9250032dcd4fa7f8721fcdb82f6e5bbde35ff377e14e4f95ff726e0b41f?inline=true)
7. Now, proceed to 'Calendar' to define rates for the newly created rate plan: 
![image](https://help.pricelabs.co/galleryDocuments/edbsn5c76d5da8b8d7c2392b684add99c38bc03184e1517b894c023df0a32463d52810b250a392e6678afc6067e3e85cec3a5?inline=true)
8. Select the room type. Notice that the newly created rate plan has no rates defined. Click on 'Bulk edit' to set up rates for the rate plan:
![image](https://help.pricelabs.co/galleryDocuments/edbsn087f01261948a7dabdf40bfadd927a4da8378afad8483c3b6d5cf0e22aa70406158485759d0c55cfe7d6b53aae6c3dfd?inline=true)
9. Define rates for the rate plan as shown below by selecting the date range, at least 1 year in future, the rate plan and the rates.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4d7074e6557bfdf279adffdb8c31b4805c8f857fd80a590a4cad99611179e4ae0c3b8a883535712156ede353ac76cb1e?inline=true)
After these steps, you should be able to review prices for your connected Booking.com listings in PriceLabs.

### iCal Sync Stops Working After Connecting Booking.com

If your iCal sync stops working after connecting Booking.com with PriceLabs, please note that properties connected to PriceLabs are still allowed to use iCal sync, provided they meet Booking.com’s standard eligibility criteria.
However, iCal sync is managed directly by Booking.com. If you experience any issues with iCal syncing to other OTAs, please contact your local Booking.com support team for assistance, as PriceLabs does not have control over the iCal tool.
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.✅ With these steps, your PriceLabs-Booking.com integration should run smoothly!
