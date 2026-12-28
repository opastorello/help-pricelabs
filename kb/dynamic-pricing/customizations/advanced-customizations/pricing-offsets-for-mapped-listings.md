---
title: "Pricing Offsets"
permalink: "pricing-offsets-for-mapped-listings"
article_id: "388498000006733293"
source: "https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings"
category: "dynamic-pricing/customizations/advanced-customizations"
updated: "2026-07-23"
created: "2020-01-22"
tags: "pricing offset between parent and child, pricing offsets, offset, mark up"
---

# Pricing Offsets

The **Pricing Offset** customization allows users to apply a **Fixed** or **Percent** price adjustment on the **Recommended Price** after all other customizations have been applied. This feature is especially useful for ensuring comparable pricing across different channels or increasing prices on specific platforms to account for extra fees.

## **Before You Start**

- Available to all users in **PriceLabs**.

- This customization applies after all other pricing adjustments, including **Fixed Price Overrides and Orphan Discounts**.

- This is also applied after the **minimum **and **maximum price** so:

  - if your offset is a discount, it may make your price go below your minimum price.

  - if your offset is a premium, it may make your price go higher your maximum price.

- For PMS users: The final adjusted price will be pushed to the **PMS**, which will then distribute it to all connected channels—verify before enabling this setting.

## **Benefits of Pricing Offset**

- Adjusts final prices **above or below** the recommended price by a **fixed amount or percentage**.

- Helps **maintain price parity** across different listing platforms.

- Allows users to **increase prices for specific channels** to cover additional fees or commissions.

  - For example, if you have listings posted in two different channels and each channel has different fees or commission. You can calculate the different in commission and apply a pricing offset to increase or decrease the rates of one of the channels to match the other.

  - Let's assume:

    - OTA A charges a commission of 15%

    - OTA B charges a commission of 10%

    - Because OTA A has higher fees, you can add a 5% increase as Pricing Offset to OTA A so that the final rates in the channel is higher to match the commission to be deducted and your income remains the same for both channels.

- Works even for **unmapped listings**, providing flexibility in pricing strategy.

## **Options for Pricing Offsets**

- **Fixed Offset:** Adds or subtracts a set amount from the Recommended Price.

  - Biggest discount that can be applied is 40.

  - Biggest premiums is 500.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfbc285b135bbedf69254578c8bda00f4dd669c4107aa235d194b50db36b27c97b822b0042a4c1b91be56154a024e234c?inline=true)

- **Percent Offset:** Increases or decreases the Recommended Price by a percentage.

  - Biggest discount that can be applied is 40.

  - Biggest premiums is 500.
![image](https://help.pricelabs.co/galleryDocuments/edbsn5ab2530e229e2baf6fa5f4ded977ee378ec7555ee33a689beb743c323cf4de44edfc3b9076df27db0abd37d2fb2baa19?inline=true)

## **Steps to Apply Pricing Offset**

### **For Mapped Listings (e.g., Airbnb & VRBO)
**
**
**If the listings are mapped, the offset should be set at the account or group level. If set at the listing level, it gets removed whenever a change is made to the parent listing. Please follow the steps below.
1. Navigate to **Dynamic Pricing** →  **[Customizations Page](https://pricelabs.co/customization).
**
2. [ ](https://pricelabs.co/customization)On the **Account **or **Group Tab,** c**lick **Edit**  **across the desired channel (e.g., Airbnb).

3. Select **All Customization** and click the **Pricing Offset**.

4. Select **Fixed** or **Percent** as the offset type.

5. **Turn on the toggle switch **and enter the desired offset value (e.g., **10****% higher** for Airbnb compared to VRBO).
6. Click **Save Changes**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc6020c3cb02676cc78e5d33b92e737a701bc5f20c779e98d37a89147df6cc36332f34bf155a058b4fec04159ed4c9fbb?inline=true)

If all other pricing settings remain identical between Airbnb and VRBO, the system will **maintain parity**, but the rates sent to Airbnb will be **exactly 10% higher** than those sent to VRBO.

### **For Unmapped Listings**

1. On the **[Pricing Dashboard](https://app.pricelabs.co/pricing)**, click **Review Prices** on the desired listing, then click **Edit** under Customizations.
2. Navigate to **All ****Customizations →  Pricing Offsets**.

3. Follow the same steps as above to apply a **Fixed or Percent** offset.
![image](https://help.pricelabs.co/galleryDocuments/edbsn3eda5d9e02513de6df969203b460ef3fe4461bfc83b731a6eac517ec4d0dadd10c1e238816d05b24fae8a580ebbf5d4b?inline=true)

## **Additional Notes**

- **Pricing Offset applies on top of all other customizations**, which means the adjusted Recommended Price could exceed the **Maximum Price** or fall below the **Minimum Price**.

- **PMS Users Caution:** If using a PMS connected to multiple channels, the **offset-adjusted price will be pushed to the PMS and then distributed to all linked channels**, potentially causing unintended price changes.

## Video
