---
title: "Length of Stay Pricing Adjustments "
permalink: "length-of-stay-pricing"
article_id: "388498000055688740"
source: "https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-09-30"
created: "2022-01-05"
tags: "los, length of stay"
---

# Length of Stay Pricing Adjustments 

**Length of Stay (LOS) Pricing** is a flexible pricing strategy that adjusts the nightly rate based on how long a guest is planning to stay. This customization allows you to apply a **percentage-based premium or discount** on the final recommended price *after* all other customizations have been applied.

## Before You Start

1. This customization is only available to listings syncing with selected PMSs. To see if this feature is available to you, please see: [**Availability**](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing#SuperControl:~:text=directly%20in%20SuperControl.-,Availability,-This%20feature%20is).

2. We are constantly adding support for more PMSs. If yours isn’t listed, please reach out to us!

## Common Use Cases

- You want to **accept shorter bookings at higher rates
**
  - e.g., 1-night stays at a 30% premium, 2-night stays at a 10% premium

- You want to **encourage longer bookings** with tiered discounts

  - e.g., 7+ nights = 10% off, 14+ nights = 15% off

Note: In many PMSs, weekly and monthly discounts can be used for this too. For more information, please see: [**Weekly and Monthly**](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount) Discounts

## Minimum and Maximum Price

The **Minimum Price** is the lowest price you set for the specific length of stay and the **Maximum Price** is the highest price you set for the specific length of stay. While it is not always necessary to set this as you already have minimum or maximum prices set for the daily prices, if you also want to set a minimum or maximum price depending on how long a guest books your listing, you can enable this feature by ticking the box on the Length of Stay Pricing table. Please note that the stated** Minimum and Maximum Price in this section is for each night **during the stay, not for the entire stay duration. ![image](https://help.pricelabs.co/galleryDocuments/edbsnde81424c4d7f34f7874e365c115615d5608db814307b9c0d754ebf7ceaf2f25aa14a741c3cabc43ab953ae87daa4710d?inline=true)

## How to Set Up LOS Pricing Adjustments

1. Go to your **[Pricing Dashboard](https://pricelabs.co/pricing)**, then click **"Review Prices"** for the listing.

2. Click **"Edit Customizations"**.

3. Under the **All Customizations** tab, select **"Length of Stay Pricing"**.

4. Enable the **Length of Stay Pricing Adjustments** toggle.

5. Click **"Edit Adjustments"**.

6. Set your desired pricing rules.

7. Click **"Update Changes"** when you're done.

8. Click **Save Changes.
![image](https://help.pricelabs.co/galleryDocuments/edbsn64eb94a6f32f67db26f5e5f283642dabaf0b5200d41825cb5aec6b1eed043ce780d84397f793b1cd4f62aae92dd6374e?inline=true)
**

## Setting Rules: Best Practices & Limitations

- All fields for **Premium/Discount** are required (same goes if using Min/Max Price).

- Stay length logic uses **"greater than or equal to"**:

  - For example, if first row is “≥ 1”, and second row is “≥ 5”, the first row covers nights 1–4.

- Longer stays must not have higher premiums:

  - Not allowed: 2 nights = 20% premium, 3 nights = 25% premium

  - Allowed: 2 nights = 25% premium, 3 nights = 20% premium

- This customization is applied **on top of** other price customizations.

## PMS-Specific Notes

### SuperControl

1. LOS premiums/discounts can only be set in PriceLabs for up to 7 nights. Once set, we will push these prices to SuperControl as Short Break Pricing. It will automatically disable the daily pricing and also activate Short Break Pricing for the listing in SuperControl.

2. Any LOS rules set for >7 nights will be ignored.

3. For any >7 nights bookings, SuperControl will calculate the prices for the extra nights depending on the settings. It can be pro-rated OR the full LOS price for the extra nights, depending on the property settings. There is a checkbox in the main property settings for this option.
![image](https://help.pricelabs.co/galleryDocuments/edbsn3ff54d99c79cd4369f8109ec8deb8c4a0c33c3989d2b3a14a3ff05651f42b1136d974db98b3ff0a7ba77e627d231cac8?inline=true)
4. If LOS is disabled, the next sync will push daily prices for the listing and it will automatically switch the listing back to daily prices. So if you want to immediately turn daily pricing ON for a listing, then after disabling LOS in PriceLabs, click on "Sync Now" to turn daily pricing ON or manually do so directly in SuperControl.

## Availability

This feature is only available for the following:

[](mailto:support@pricelabs.co)[](mailto:support@pricelabs.co)

[](mailto:support@pricelabs.co)
| PMS | LOS pricing |
|---|---|
| Avantio | Yes |
| Ayrton | Yes |
| BookingExperts | Yes BUT an exclusive feature - please reach out to support@pricelabs.co to enable it for your account. |
| Bookingmood | Yes |
| BookingSync (Smily) | Yes BUT an exclusive feature - please reach out to support@pricelabs.co to enable it for your account.Have also implemented Mid term pricing. BS does not allow a 0 in LOS adjustments, so it should be non-zero. |
| Boom | Yes but only % discount and premiums. Min and max prices are not supported |
| Hostify | Yes - But if LOS is set up in PriceLabs, the weekly monthly discounts in PL will not be pushed. |
| Lodgify | Yes |
| Oasis Rentals | Yes |
| Ownerrez | Yes (No Premiums only discounts) |
| Pordal | Yes |
| RentalReady | Yes |
| Rentals United | Yes |
| RentalWise | Yes |
| Sherlock | Yes |
| Stays | Yes |
| Streamline | Yes - only for Y-STD rate type. |
| Studeo | Yes |
| Suches Vacations | Yes |
| SuperControl | Yes - We push LOS pricing based on the adjustments on nightly prices. We don't push "Short Break Pricing" which is typically a % adjustment on weekly prices |
| Track | Yes(weekly and monthly rates only) - please reach out to support@pricelabs.co to enable it for your account. |
| VillaVEO | Yes |

## Additional Notes

- If you don’t see this option, it means your PMS doesn’t currently support it.

- For mid-term stays (>30 days), we support LOS pricing with **BookingSync** once activated.

- Have a lot of listings? Consider using **[Account or Group-level LOS adjustments](https://help.pricelabs.co/portal/en/kb/articles/account-group-customization)** from the Customizations page.

## **Video
**
**
**
