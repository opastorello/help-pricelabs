---
title: "Extra Person Fee"
permalink: "extra-person-fee"
article_id: "388498000113237003"
source: "https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-05-09"
created: "2023-02-18"
tags: "extra person, extra fee, extra person fee, additional person"
---

# Extra Person Fee

In short-term rentals or hotels, property managers often charge extra when more guests stay than the base occupancy allows. This is where the **Extra Person Fee** comes in.

1. This is an automation feature in PriceLabs that helps you charge additional fees when the number of guests exceeds a set limit.

2. Available as part of your pricing automation settings to simplify revenue management tasks.

## **Available Options in PriceLabs**

1. **Fixed Fee**: A specific dollar amount added per extra guest.
  1. *Example*: `$70 after 3 guests` – A guest count of 5 will result in an extra fee of $140.

2. **Percentage Fee**: A percentage of the nightly recommended rate, added per extra guest.
  1. *Example*: `10% after 8 guests` – If tonight’s rate is `$217`, each extra guest is charged ~$22 (rounded).
  2. For 10 guests, that’s `2 extra guests × $22 = $44`.

The percentage-based extra guest fee is calculated **only for the check-in day** (not for every night), as we do not send per-night variations for this fee. If that’s not suitable, choose the **Fixed** option.
## **How to Set Up Extra Person Fee in PriceLabs**

1. Go to the **[Pricing Dashboard](https://app.pricelabs.co/pricing)** and click **Review Prices** on the listing.
2. Click **Edit Customizations**.
3. Navigate to the **All Customizations** tab.
4. Scroll to and select **Extra Person Fee**.
5. Toggle it ON and set your preferred fee type (Fixed or Percent) and thresholds.
6. Click **Save Changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn83d4868b23a8e9719e8cac989e1e45ca51f87a6ff6d905d2785772b943b69c57138d2fee76a3caf6ce7e8b8bccc96d97?inline=true)

Optionally, click Sync Now to apply immediately; otherwise, changes will sync during the nightly update.
### **Supported PMS & OTA Systems
**
[](mailto:support@pricelabs.co)

| PMS | Extra Person Fee |
|---|---|
| AdvanceCM | Yes, set in PriceLabs - otherwise it will be overwritten |
| Avaibook | Yes |
| Bookingmood | Yes |
| BookingSync (Smily) | Yes |
| Cloudbeds | Yes - Please reach out to support@pricelabs.co so we can enable it for you. |
| Deskline | Yes |
| Eviivo | Yes (but recommend setting up on eviivo)If Rate Type in Eviivo is perRoom or perAdultChild, then extra guest fees should be set directly in Eviivo.If Rate Type in Eviivo is perOccupancy, then users can set extra person fees in PL. We will push exact room charges by calculating the total price for the number of guests upto max occupancy. |
| EZCloud | Yes |
| FNS Rooms | Yes |
| Guestwisely (Formerly Villas365) | Yes |
| Guesty | Yes - but not supported in Guesty lite |
| Hoone | Yes |
| Host | Yes |
| Hostex | Yes |
| Hosthub(Syncbnb) | Yes |
| Hotelizer | Yes (adults only) |
| Interaction Booking Manager | Yes |
| Italianway(Kalisi) - no price updates | Yes |
| Lodgify | Yes, set in PriceLabs - otherwise it will be overwritten |
| MisterPlan | Yes |
| NewBook | Yes |
| Pordal | Yes |
| Pxsol | Yes |
| Previo | Yes |
| RentalReady | Yes |
| Rentals United | Yes, set in PriceLabs - otherwise it will be overwritten |
| RentalWise | Yes |
| Rentlio | Yes - only for per occupancy rate plans for Rentlio Pro users. |
| ResNexus | Yes - We can also update fees for additional guest types like child, pet, etc. via Manage Listings=> Extra Guest Mapping screen. If the you have resnexus listings but doesn't see any hotels in extra guest mapping then please re-import your listings. |
| RNS | Yes |
| SabeeApp | Yes |
| SearchAndStay | Yes |
| Secra | Yes |
| Sherlock | Yes (adults only) |
| Stayntouch | Yes |
| Suches Vacations | Yes |
| Tokeet | Yes, set in PriceLabs - otherwise it will be overwritten |
| URBooked | Yes |
| WebHotelier | Yes (adults only) |
| WebReady | Yes |
| Zeevou | Yes |

### **Important Notes**

1. **Eviivo Users**:
  1. Supported only for rate types set to **Per Occupancy**.
  2. Not supported for **Per Room** or **Per Adult/Child** — set those fees directly in Eviivo.
  3. PriceLabs calculates and pushes exact room charges for guests up to the maximum occupancy.

2. **Guesty Users**:
  1. Feature only supported for **Guesty Pro**. Not available for **Guesty for Hosts**.

3. **Lodgify Users**:
  1. When a reservation change happens (e.g., guest count change) **on Airbnb**, the extra person fee will not update unless other reservation elements are also changed.
  2. This limitation comes from Lodgify, not PriceLabs.

For any PMS not listed, set the extra person fee directly in your PMS or OTA dashboard.

## **FAQs**

**Q1: Will a fixed $ fee apply per guest per night?**
**A1:** Yes, it applies per guest **per night** after the threshold is reached.

**Q2: What if my PMS or OTA isn’t listed?**
**A2:** Set the fee directly on your channel or PMS system.

## **Reminders**

1. Final nightly rates may vary if you’ve made pricing changes outside of PriceLabs.
2. Our supported PMS/OTA list is growing. If your system isn’t listed, or you’d like to confirm support, reach out to us at **[support@pricelabs.co](mailto:support@pricelabs.co)**.

## **Video
**
