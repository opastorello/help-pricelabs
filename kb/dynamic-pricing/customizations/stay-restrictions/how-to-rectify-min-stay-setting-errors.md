---
title: "What happens when Minimum Stay or Check In/Out restriction is removed from PriceLabs?"
permalink: "how-to-rectify-min-stay-setting-errors"
article_id: "388498000080040246"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-rectify-min-stay-setting-errors"
category: "dynamic-pricing/customizations/stay-restrictions"
updated: "2026-12-15"
created: "2022-07-18"
tags: "delete restriction, delete minimum stay, remove check out, remove minstay, remove check in, remove restriction"
---

# What happens when Minimum Stay or Check In/Out restriction is removed from PriceLabs?

When you remove a customization from PriceLabs, it's important to understand that the system **does not** automatically revert to default settings on your OTA or PMS. Instead, the last pushed customization will **remain active** until you manually update the settings.

To avoid potential issues, you must make the necessary changes **before** removing a customization.

## **Important Note on Restriction Based Customizations**

This applies specifically to restriction-based customizations such as:

- Minimum Stay Settings (default or overrides)

- Check In and Check Out restrictions

If you turn **OFF** these settings in PriceLabs, the **last pushed restriction will still remain** on Airbnb or your PMS.

## **Steps to Remove a Customization Correctly**

1. **Update the setting in PriceLabs** → Make the desired changes.

2. **Sync your account** → Click **"Sync Now"** to push the updated settings.

  1. This ensures that the latest information is applied to your platform, preventing discrepancies.

3. **Only then, turn off the customization.**

If you **skip Step 2**, the old customization will continue to exist on your platform. Simply removing it from PriceLabs **will not** remove it from your PMS/OTA.

Let's understand this in more depth.
## **Removing/Updating Minimum Stay Customizations**

PriceLabs allows you to apply **Minimum Stay** settings at different levels:

- **Listing Level
**
- **Group Level
**
- **Account Level
**
- **Date-Specific Overrides**

**Note:**

- Date-Specific Overrides **require** a default Minimum Stay at the listing level.

- If you don’t have a default Minimum Stay at the listing level, you can still use overrides at the **group/account level** (not recommended but possible).

### **Removing a Default Minimum Stay**

If your listing had a default Minimum Stay and you want to change it, follow 

1. **Example:** You previously set a **default minimum stay** of 3 nights but now want **1 night for weekdays and weekends.
**

**Solution:**

- First, update the Minimum Stay in PriceLabs to **1 night for weekdays and weekends**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnadf093e8c0e29eb597415eea572b95af1a187496f1a6b45e25cd0c964105672f3f951bee9434259ae773a78917b35b13?inline=true)
- Click **"Sync Now"** to push the new setting.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8ac1269ca4532e07857f193153dfa673c60289cdda091c7dac572b3585d44c178cc033b72d88a1dac8b045327980c072?inline=true)

- **Then, turn off the customization.
![image](https://help.pricelabs.co/galleryDocuments/edbsnaf1ed099eea863757e805c7d7e959f0aafe9aa45d2955d0304d383a733a8a90d19540ba220c324ef210c7e9848ecd3a1?inline=true)
**

### **Removing a Date-Specific Override**

If you had an override pushing a different Minimum Stay for certain dates, follow the same rule.

1. **Example:** An **erroneous override of 250 nights** was pushed to the PMS in the last sync.
![image](https://help.pricelabs.co/galleryDocuments/edbsn3734dc08ff8db6f5587066dbb9697c69bb1171cb2dd7e666868b3f14d05057b5cb8c74eb96cdc4bcaa7daa82531ef41c?inline=true)

❌ If you simply **remove the override**, the **250-night restriction will still remain** because that was the last pushed setting.

✅ **Solution:**

- First, click on the override and **remove** it.

- **Sync immediately** so the default Minimum Stay (e.g., 4 nights) replaces it.
![image](https://help.pricelabs.co/galleryDocuments/edbsnb84f223340babbdd160c95a586d84fcf773ad0b9d8d5b1ab6ffdce74f3a4279e079fc78576c7df6a24891533a3c75102?inline=true)

**Tip:** If the override is removed, the **default Minimum Stay** will be pushed in the next sync. However, syncing immediately ensures the update is applied without delay.
Note: In case your listing does not have a default minimum set, then we will not be able to send a default value and the last pushed value set by the override will remain. To avoid this, please ensure that the listing has a default minimum stay setting. Click[ **here to learn how to set one**](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights).

## **Removing/Updating Check In & Check Out Restrictions**

Check In and Check Out restrictions work the same way as Minimum Stay settings.

1. **Example:** You had specific **Check In and Check Out restrictions** set in PriceLabs. Now, you want to **allow Check In and Check Out on all days**.

❌ **If you simply turn off the toggle, the restrictions will still apply** on your PMS/OTA.

✅ **Solution:**

- Instead of turning it off, **update the restriction settings first** in PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn5ef555ee53696b1bac39464422e33dace01c85e49de8f0b85e9a60e33d6426b74075ba9659a6536598f0307bd8061efa?inline=true)
- Click **"Sync Now"** to push the update.
![image](https://help.pricelabs.co/galleryDocuments/edbsn752305d3e3f4984c8e18f477c12ffe69e91f609debc0879a42954a449f46b005eda6917157e058f8d5e804c7caecddaa?inline=true)

- **Only then, turn off the customization.
![image](https://help.pricelabs.co/galleryDocuments/edbsn0cabd4c95943c3b04726dd96cf7afdb50f8e66580b43927dd3b60ff0cce88e55ca4bc065fc9994d29a58413d3479e2a5?inline=true)
**
Note: In case your listing does not have a default Check In and Check Out set, then we will not be able to send a default value and the last pushed value set by the override will remain. To avoid this, please ensure that the listing has a default Check In and Check Out setting. Click [**here to learn how to set one**](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature).
## **Additional Notes**

- If you **unsubscribe from PriceLabs**, the **last pushed prices** will **remain** on your platform.

- If you want **fixed prices** before unsubscribing:

  - Create a **Date-Specific Override** for the entire calendar.

  - Set the desired fixed price.

  - **Sync one last time** before turning sync off for all listings.
