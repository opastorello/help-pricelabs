---
title: "How to integrate PriceLabs with Eviivo"
permalink: "eviivo"
article_id: "388498000042588349"
source: "https://help.pricelabs.co/portal/en/kb/articles/eviivo"
category: "dynamic-pricing/integration/a-f"
updated: "2025-08-05"
created: "2021-08-18"
tags: "eviivo"
---

# How to integrate PriceLabs with Eviivo

PriceLabs can **update daily rates, minimum stay requirements, and check-in/check-out restrictions** for your **Eviivo listings** for up to **540 days in advance**. 

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
### **Before You Start**

Before integrating eviivo with PriceLabs, ensure that:

- You **contact eviivo support** to obtain your **Client ID and Client Secret**.

- If you already have listings imported but need to add new properties, you must **request eviivo to update your key** with the new properties.

## **Step 1: Retrieve your Client ID and Client Secret from eviivo
**

1. [**Log into eviivo suite**](https://on.eviivo.com/Account/Login) and click on **Help **to chat with eviivo.

  1. You can then ask eviivo support for your **Client ID** and **Client Secret**.

## **Step 2: Connecting eviivo to PriceLabs**

1. Log into **PriceLabs**.
2. Click **"Add Your Listings"** (if you have no listings) or **"Add/Reconnect Listings"** (if you already have listings).
3. Select **"PMS / Channel Manager"**, then search for **eviivo** from the dropdown menu.
4. Enter your **eviivo credentials** and click **"Connect"**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0fed3ad8af6b79617d2468f274c3bb0ea688eef81e1afcdbc857069f87ae4c3f521d2749f941cde03e7396821d4b1533?inline=true)

If your key is deactivated or invalid, contact **eviivo support** as deactivations are managed exclusively by eviivo.

## **Step 3: **Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Eviivo account to verify updates

## **Step 4: Additional Settings (Optional)**

### **Rate Plan Offset Adjustments
**

![image](https://help.pricelabs.co/galleryDocuments/edbsne4697c48ce3b45c5984a4a535b3a795efa665202db26b553e86cd8982af87695b06e1e12ce9e31253ae46b4796b89fda?inline=true)
**Eviivo **supports **three rate types**:

- **Room rate**
- **Occupancy-based pricing** (pricing per number of guests)
- **Per Adult/Child pricing** (different fees for adults vs. children)

To specify **rate offsets**, navigate to **Rate Plan Customization** in PriceLabs:

- Adjust rates as a **fixed amount** or **percentage**.
- Choose **"Price and Restrictions"** (updates both price & minimum stay), **"Price"** (updates only price), or **"None"** (skips that rate plan).
![image](https://help.pricelabs.co/galleryDocuments/edbsn887e64b09dae27ff2c78932d33197697691261e9f07a8ec38f4cfdc8a9cd56fb83ff418910f20fe390e52d0540410e8d?inline=true)

**Eviivo ****does not support Length of Stay (LOS) pricing adjustments** via PriceLabs, but similar effects can be achieved using **Rate Plan Adjustments**.

### **Setting Extra Person Fees**

- **If no extra guest fee is set in PriceLabs**, eviivo will use the existing settings for different rate types.
- **If an extra guest fee is set in PriceLabs**, it will update only for the **Per Occupancy** rate type, **not** for **Per Adult/Child** or **Per Room** rate types.

To ensure correct pricing, update your **base price in PriceLabs** if the reference occupancy in eviivo changes.

## **Troubleshooting Common Issues **

### Issue: 'Unable to get your listing details from eviivo'

Cause: If you receive this error when reviewing prices in PriceLabs, it may indicate an incomplete setup in eviivo.
Solution:

1. **Contact eviivo Support** – Raise a case via the **Help screen** in the eviivo Suite.
2. **Wait for Synchronization** – Once eviivo finalizes the setup, allow time for rates & availability to sync.
3. **Follow Up if Needed** – If the issue persists, reach out to eviivo support again.

### Booking.com Monthly View When Connected Through Eviivo
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Eviivo integration should run smoothly!
