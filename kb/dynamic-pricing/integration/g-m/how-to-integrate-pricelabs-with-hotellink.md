---
title: "How to Integrate PriceLabs with Hotel Link"
permalink: "how-to-integrate-pricelabs-with-hotellink"
article_id: "388498000553141562"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotellink"
category: "dynamic-pricing/integration/g-m"
updated: "2026-11-02"
created: "2026-07-07"
tags: "hotel link, hotellink"
---

# How to Integrate PriceLabs with Hotel Link

PriceLabs can send **daily rates** to Hotel Link listings for dates up to** 700 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## Before You Start

1. For more information, you can also check Hotel Link's [**How to use PriceLabs Price Fee
**](https://help.hotellinksolutions.com/using-pricelabs-price-feed)
2. **Manual Rate Updates:** PriceLabs recommendations are available in the Hotel Link extranet, but rates must currently be reviewed and updated manually by the hotel. Changes made in PriceLabs are not automatically reflected in the Hotel Link calendar. Automatic rate updates may be introduced in a future phase of the integration, but no timeline has been confirmed.

## Step 1: Connecting Hotel Link to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Hotel Link **from the dropdown.

4. Tick the checkbox to "**Allow Hotel Link to add listings to your PriceLabs account.**" Then click **Save.

![image](https://help.pricelabs.co/galleryDocuments/edbsn089c45a8c1bbfede46820b18735e118b509b1469b104d00ec2a2c2c0ecc2581acf83012485b015b3831b9dad4bb95137?inline=true)

**

## **Step 2: Connect & Setup in Hotel Link**

1. Log in to your Hotel Link account

2. Navigate to **Upselling tools ******→ R**evenue Management → PriceLabs**.

3. Read the Instructions tab first to know about the cost of PriceLabs. The cost of PriceLabs varies depending on the number of Synced listings in any billing cycle and the location of these listings. Once you are ready, proceed to the mapping step. 

4. Mapping step:

  1. Enter your PriceLabs email: Enter the email address you used to register your PriceLabs account. The email address can be entered once. After you save it, the field becomes read-only.
![image](https://help.pricelabs.co/galleryDocuments/edbsna56e5c3b037076e466e842f12f864fc2fa2509ff45baa133b3ad65d7632cc7e18b7caa011605b391c5bde8fea63a6120?inline=true)

  2. Create a room: Select the rooms and rate plans you would like to connect with PriceLabs and click on 'Create'. After successfully creating it, you can set the Room to 'Available' or 'Unavailable' by toggling the switch.
  3. Select at least one rate plan to sync prices with PriceLabs.
  4. Once you have completed the steps, click Save to store your setup.
![image](https://help.pricelabs.co/galleryDocuments/edbsn68cfdd021d35aff464d5a4f3cab1f7df9be8861d81be4bc556cf5c77065878b41ba11dfe8ab15ff9032fd29f1ed08e37?inline=true)

5. Additional step for non Front Desk users: Fill in the Maximum Room Quantity popup:

  1. When you click Save, the system will automatically check whether all rooms connected to PriceLabs have the Max Rooms Available field in Rooms setup filled in. PriceLabs requires “Max Rooms Available” data in order to successfully sync both pricing and availability.
  2. If any room is missing this information, a popup will appear listing all affected rooms. You will need to fill in the required fields before saving can proceed. Depending on your room type, you will see the following fields:
![image](https://help.pricelabs.co/galleryDocuments/edbsn68cfdd021d35aff464d5a4f3cab1f7dfe1654731e9d3dcc2d7a60e6ab21b7898559b613055ef497a6f428f62e122de90?inline=true)
    1. Apartment, Bungalow, Bure, Cabin, Campsite, Chalet, Cottage, House, Room, Tent, Villa: Enter the Max Capacity for each affected room.

    2. Dorm, Other: Enter both the Max Capacity and the Capacity per Unit for each affected room.

  3. Once all required fields are completed, click Save again to proceed. 
  4. Once connected, your created room types will appear as listings in your PriceLabs dashboard.

6. Click the 'Push Bookings to RMS' button.
![image](https://help.pricelabs.co/galleryDocuments/edbsnab2d1b96636efbf48dd6ebe5d1d5ccab57b90f17c8624d4e53ea4d0c99ad0b89fd472ee22f70099bd12e224d70b489b6?inline=true)
  1. Select the start date to push all managed bookings (from past to future) into the PriceLabs system.
  2. Click 'Confirm'. Hotel Link pushes every booking with a check-in date from the chosen day onwards, including all future bookings.

  3. After this first push, the button disappears for your hotel as it is a one-off action. From then on, new and updated bookings are sent automatically every 24 hours.

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Hotel Link account to verify updates

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Hotel Link integration should run smoothly!
## Additional Information

### How to Deactivate Connection

To deactivate the PriceLabs connection, you need to disconnect from both Hotel Link and PriceLabs.
1. **In Hotel Link:** Click Deactive. Your existing mapping configuration will be kept, so if you reactivate later, you will not need to repeat the initial setup steps.
![image](https://help.pricelabs.co/galleryDocuments/edbsn04b6aa246ad45fbb3c85655a4fb647489c0bb894075829f7a0090bc90dd1d0a659c79fdf9233115bf1e165b390e34aca?inline=true)
2. In PriceLabs (only when you want to deactivate connection completely):
  1. Set the Sync Price toggle to OFF for the listing you want to deactivate.
  2. Unmap the listing to avoid any configuration issues. To unmap the listing, you need to:
    1. Go to [Manage Listings](https://app.pricelabs.co/mappings) > Select Mapped Listings tab
    2. Select the listing that you want to unmap.
    3. Click Unmap.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf610080aea473ac92fd26f112d0792fdb193a4fceb4a91ef9bf76fb983da0b814435dea2758f2e0a67946d3b6fb3f47d?inline=true)
