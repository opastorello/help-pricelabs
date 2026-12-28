---
title: "How to Integrate PriceLabs with Octorate"
permalink: "octorate"
article_id: "388498000006733171"
source: "https://help.pricelabs.co/portal/en/kb/articles/octorate"
category: "dynamic-pricing/integration/n-s"
updated: "2025-12-19"
created: "2019-12-05"
tags: "pms integration, octorate"
---

# How to Integrate PriceLabs with Octorate

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/check-out restrictions** to Octorate for both single and multi-unit listings for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

PriceLabs does not import **derived room types** from Octorate. If you need PriceLabs to update prices for these room types (which are not classified as rate plans), they must be set as **parent room types** instead of derived ones.
## Step 1: Connecting Octorate to PriceLabs via OAuth

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**Octorate**" from the dropdown.

![image](https://help.pricelabs.co/galleryDocuments/edbsnd38f9e39e22267a988b73d300d88ff4ccbb47c015afcdc13190f6c5fd0bea4534ddc2874657c072bd5e25f7d7ad750bb?inline=true)

4. Click "**Connect with Octorate**" and you will be redirected to Octorate's website to authorize PriceLabs to pull your properties. Click "**Allow**" to confirm.

5. Once connected, your Octorate listings will appear in your PriceLabs dashboard.

## Step 2: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Octorate account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements** will appear on the **Octorate Calendar** under **Standard view**

![image](https://help.pricelabs.co/galleryDocuments/edbsn620f89e5c4877a5921eafb9a0241da47970330c14525fa32d81979e2d98cd6c4978f090a6a5f44b85d31b6503f62b880?inline=true)

## Troubleshooting Common Issues

### Issue: Unable to Import Error

Error: *We’re unable to import your properties because your Master Account ID does not match. Please contact the Octorate Support Team via email or chat and request them to update your Master Account ID. For further assistance, feel free to reach out to us at *[*support@pricelabs.co*](mailto:support@pricelabs.co)*.*

If you receive the error above while trying to connect your Octorate account, reach out to Octorate support via Chat on your Octorate account to get your Master Account ID updated. Once this is done, you can try to connect their Octorate account to PriceLabs and it should get through.
### Issue: Octorate Location Errors

If you're experiencing issues setting your listing location or encountering lat-long errors on your **PriceLabs dashboard**, **re-set your listing location** in Octorate as shown below:

![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=hwga33ab3e4b0fe0f4f22a905fb0125814346)
Once done, reconnect your Octorate account to PriceLabs using the steps above.

### Issue: Prices are not getting updates.

**Possible Cause:** Check your listing as PriceLabs does not import derived room types from Octorate. 
**Steps**: 

1. Go to Apartments=>Manage rates
![image](https://help.pricelabs.co/galleryDocuments/edbsnafe95829e5283c32e7d70fb7cf6f3641e1805183bd5f7678b8abcd9dd10cabf675efea9f346c908420577e865571a21e?inline=true)
2. To make a derived room type a parent one, click on the pencil.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7c9313f42df1d7caa6df2fee40a683db7e61a04370337e27b82219cd08f1a608aae478234ea49774f8252ae9d6f52a41?inline=true)
3. Then in Manage rates screen, scroll down to 'Based on', open the dropdown and select 'Do not derive' and click on Save.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7ea15c47bc0053ec999a07d20e1c093325f6f12294aaf4a5f434c3d579d41ea8b90e57a6031f99b9a9766a07ec4f144d?inline=true)

### Booking.com Monthly View When Connected Through Octorate
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Octorate integration should run smoothly!
