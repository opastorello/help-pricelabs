---
title: "Advanced Minimum Price Settings"
permalink: "advanced-minimum-price-settings"
article_id: "388498000006733277"
source: "https://help.pricelabs.co/portal/en/kb/articles/advanced-minimum-price-settings"
category: "dynamic-pricing/customizations/seasonal-and-minimum-prices"
updated: "2026-10-22"
created: "2020-01-08"
tags: "seasonal, weekend, lowest price, event, far out, minimum, minimum price"
---

# Advanced Minimum Price Settings

## **General Minimum Price Rules**

- Minimum price rules follow **PriceLabs’ customization hierarchy**, meaning that certain overrides may allow prices to drop below a listing’s set lowest price.

- When setting a minimum price, you can choose from three options:

  - **Fixed** – A set minimum price.

  - **Percentage (%)** – A percentage of either your base price or default minimum price.

## **Before You Start
**

1. Some customizations listed below are available only By-Request.

  1. **Minimum Orphan Day Price** and **Minimum Last Minute Price**.

  2. If these options are not visible in your account, you can enable it through the [**Control Panel**](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel).

## **Listing Minimum Price
**

- We **highly recommend** setting a minimum price to prevent prices from dropping too low during low seasons or last-minute discounts.

- From the [**Pricing Dashboard**](https://app.pricelabs.co/pricing), click Review Prices on your listing. This can be entered in the **top left corner** when reviewing prices.
![image](https://help.pricelabs.co/galleryDocuments/edbsn58ed488a32d5025141d836b3d7ca76275378eae011cc713a58767c9472cf5e4f5f2e370657bde57ed3c1e46aa90b4da1?inline=true)

- If you manage multiple listings, you can **bulk update** them on the **[Manage Listings](https://pricelabs.co/mappings)** page
![image](https://help.pricelabs.co/galleryDocuments/edbsnd6e4d4e95bd4ab40d705681bbe96921fbcc4e7875ea78000a1c77acb33db454c8b6322c0892c25fe361591643a2813f5?inline=true)

### Note on **Fixed Price Overrides:**

- If you enter a **fixed price override** (by selecting dates and setting a specific price at the listing level) or use a **% change on base price** at the group/account level **outside the min-max range**, PriceLabs will ignore the min-max range and apply your custom price instead.

- This is the one of the few case where the min-max range is ignored.

- Learn more about this [**here**](https://help.pricelabs.co/portal/en/kb/articles/customizations-which-allow-below-minimum-prices).

## **Minimum Price Customizations**

### **Minimum Far-Out Price**

- Ensures that bookings made **far in advance** do not fall below a certain price.

  - Example: If your listing's default minimum price is **$100**, but you want bookings **90+ days out** to have a minimum of **$150**, you can set a **far-out minimum price** to guarantee revenue.

- **How to set up: 
**
  - **Edit Customizations **→ **All Customizations **→ **Far Out Prices **→ **Set Minimum Far Out Prices
![image](https://help.pricelabs.co/galleryDocuments/edbsne04ab59c805222e914f3d02034b295ae98f4fb94fc90bb47e58e1cb38b27d4a8e929806e9dab7cc7f2d989b388d31b0c?inline=true)
**

- **Note: **Minimum Far Out Price supports up to 5 rules each. You can layer multiple day out thresholds with increasing minimum prices, so the price floor steps up the further out a booking is, rather than one single blunt cutoff. 

### **Minimum Weekend Price**

- Ensures that **weekend prices** stay above a certain threshold, even during **low season or last-minute bookings**.

- **How to set up: **
  - **Edit Customizations **→ **All Customizations → Weekend Adjustments → Set Minimum Weekend Prices
![image](https://help.pricelabs.co/galleryDocuments/edbsnf12c1ced2eeb5aaf2ec3e78a0abad3c38ab5fb9b1300973a3dd96d67b390967dc2181c0478092c69205de7690353c36b?inline=true)
**

### **Minimum Seasonal Price**

- Allows setting different minimums for **custom-defined seasons**.

- You can specify minimum, base, and max prices for each season.

- Can be set as either a **fixed amount or percentage-based adjustment**.

- Any slot left **empty** will default to the regular minimum price.
![image](https://help.pricelabs.co/galleryDocuments/edbsn35f3b34e0c5db2cf4599d825203009c6deab7c1882195ddf4db91d23c7cd77ebd98e88aaed5088a8a1e5db13c51ba9b6?inline=true)

### **Minimum Event Price**

- Ensures that **specific dates or event periods** do not drop below a specified threshold.

- **How to set up: **
  - Click and **drag over multiple dates** or use the **"Add" button** to select a longer range.

  - Enter your **minimum price**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd6e4d4e95bd4ab40d705681bbe96921f8f3931abec40565ef64dc7c5fa9668a6b7f304b6da837f5dc1bd1b9078ba0b7f?inline=true)

- Example: If your base price is **$200**, you can ensure that for Jan 13-16, the price won’t fall below **base price - 20%**.

### **Minimum Orphan Day Price**

- Sets a **specific minimum price** for orphan days, independent of your default minimum price.

- **How to set up: **
  - **Edit Customizations → All Customizations → Orphan Day Prices → Set Minimum Orphan Day Prices
![image](https://help.pricelabs.co/galleryDocuments/edbsn5598bb6766be98642b61d8e83e9bb08247992f04d0002c41c83dba137b38449fede829f4e973ca30318f5bb4bdf2f9f1?inline=true)
**

### **Minimum Last-Minute Price**

- Adjusts the **minimum price for last-minute bookings**, separate from regular minimum pricing.

- Example:

  - Higher minimum price for **advanced bookings**.

  - Lower minimum price for **last-minute bookings** to encourage occupancy.

- **Access this setting via:
**
  - **Edit Customizations **→ **All Customizations **→ **Last Minute Prices **→ **Set Minimum Last Minute Prices
![image](https://help.pricelabs.co/galleryDocuments/edbsne04ab59c805222e914f3d02034b295ae701b8ceebaea8589bc02bec3b62867543b0d5f220c53367cf8254ddfe971a819?inline=true)**

- **Note: **Minimum Last Minute Price supports up to 5 rules. You can layer multiple day out thresholds with decreasing the minimum prices, so the price floor steps down the closer in a booking is, rather than one single blunt cutoff. 

## **Additional Notes**

### **Calculation Rules**

- If the **calculated price** falls **below your set minimum**, the system will apply your **minimum price**.

- If the **calculated price** is **above your set minimum**, it will be used as-is.

- If **Minimum Price** is set to **"% Change on Minimum Price"**, this percentage change is applied **after all Minimum Price customizations** (except Date Overrides). This includes **Far Out and Seasonal Minimum Prices**.
