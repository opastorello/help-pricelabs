---
title: "Setting Dynamic Minimum Stay Restrictions in PriceLabs"
permalink: "understanding-min-nights"
article_id: "388498000006733073"
source: "https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights"
category: "dynamic-pricing/customizations/stay-restrictions"
updated: "2026-12-15"
created: "2019-07-22"
---

# Setting Dynamic Minimum Stay Restrictions in PriceLabs

Minimum Stay Restrictions in PriceLabs allow you to control the minimum number of nights a guest should stay at your property. These settings require a good understanding of your market and the type of bookings you aim to attract.

# Types of Minimum Stay Settings

1. **Min-Stay on Arrival** – The minimum stay requirement is applied based on the check-in date.

2. **Min-Stay Through** *(specific to MiniHotel and Lodgify)* – The minimum stay must be met for all dates between check-in and check-out, excluding the check-out date.

# How to Set Minimum Stay Settings

Like other customizations, you can apply Minimum Stay Settings at the **Listing, Group, or Account level**. To access these options:

-

Click the **Edit** button in the **Customizations** panel. Then, select **Stay Restrictions** and turn on the toggle for** Minimum Stay Settings**.
![image](https://help.pricelabs.co/galleryDocuments/edbsne15575e820e593eccc407fa498a69e1e88508dea671a945c2df7ba206fb46d62083a41c91726ab1984df48b892c78f74?inline=true)

# Available Options for Minimum Stay Settings

## PriceLabs Recommended (PriceLabs Dynamic Minimum Stay)
![image](https://help.pricelabs.co/galleryDocuments/edbsn97373c0b62c1a29c1813dd0ff70f4eec9bc9562e9b69fc1ae8a4f9d1a06b8fa30912be7a6c06c76d78aad1f7eaf3f36a?inline=true)
With this option, **PriceLabs automatically applies the recommended minimum stay requirement**. You simply need to enter the Lowest Minimum Stay and **PriceLabs will never go below it**. If PriceLabs Recommended is selected, the recommendations auto-refresh every month.
There are three options:

1. PriceLabs Recommended (Short-Term Rental)

2. PriceLabs Recommended (Mid-Term Rental)

### **Lowest Minimum Stay and a Highest Minimum Stay**

1. **Lowest Minimum Stay Allowed** - your lowest minimum stay to make sure our recommendations don't go below the shortest number of days you allow.
2. **Highest Minimum Stay Allowed** - your highest minimum stay to make sure our recommendations don't go above the most number of days you are willing to accept.

3. **Lowest Orphan Gap allowed**  - your lowest minimum stay specifically for Orphan Gaps. This can be lower or higher than the **Lowest Minimum Stay Allowed**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn3ddb56d79a28fd215b7c15b96b2be1f156d97410b94da6e25a700ea6df9180985e8b26f567eac8cbdaecc756eb413b85?inline=true)

### Recommended Minimum Stay Settings Overview

1. This table shows the dynamic recommended minimum stay for the next months.

2. This also allows you to review the minimum stay recommendations after adding or changing the **Lowest Minimum Stay** and a **Highest Minimum Stay
![image](https://help.pricelabs.co/galleryDocuments/edbsnac779702b1a636008418b570d4e19f6d22fd1204613785acf0d068a536e4442bf9b73cd10fd0de84fe002d935ece55c8?inline=true)
**

### **Adaptive Occupancy Adjustment**

1. This is a dynamic intervention by PriceLabs which will automatically reduce your minimum stay if you are not performing well compared to the market. Reducing your minimum stay will help you get more bookings.

2. If your listing's occupancy for the next 90 days is below the market, We'll reduce the minimum stay:

  1. By 1 night if it's 10-20% lower than the market
  2. By 2 nights if it's more than 20% lower than the market

  3. For example, if your market driven minimum stay recommendation is 3 nights and your occupancy is 10% lower than the market, your minimum stay required would be 2 nights.

3. The minimum nights will not go below the lowest minimum stay allowed

4. This is only seen on tooltip, and in the summary we just show our recommended number

### Holiday and Events

PriceLabs Dynamic Minimum Stay recommendations take into account events and holidays as guests typically are willing stay longer for these dates, and increasing the minimum stay can lead to more revenue and less operational costs.

1. This only applies if the event is flagged as important AND the pricing Demand Factor is at least +10%.
2. We look at length of holiday and compare it with the recommendation to determine if we should add 0, 1 or 2 nights.
3. Last minute for events/holidays: If the stay date is within 60 days, we dampen the event/holiday bump to make sure there are healthy chances of booking.
4. Adaptive Occupancy Adjustment still applies on top of events/holidays.

### **Manually overriding PriceLabs Recommendation for certain dates
**

1. You can always override PriceLabs manual recommendations, by applying a Data-Specific Override. Just select the dates on the pricing calendar, and fill out the form that popups up. Video below -

![image](https://help.pricelabs.co/galleryDocuments/edbsn8f1ca6203fb8633392f9850fbea40a8ff49302f22edb932cd39380a138b9486187496bae6c95ec7219fc3b1f378cd7ab?inline=true)

## **Setting ****Custom Minimum Stay 
**
If you prefer to set up your own minimum stay rules, you can simply select the "Custom" option from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2b89aecb513113ae3bf4284927d79dab263cd44440246bb12f5847289e493f2e23fdad8d26958ffad1f2fe5f91914fb9?inline=true)

### Weekdays and Weekend vs Day of Week
If you select Custom, you can enter a minimum stay value for Weekday and Weekend or for each Day of Week. 
![image](https://help.pricelabs.co/galleryDocuments/edbsnc4d43b52cbe30c0e56120653dce524951a085fa25d1648912342cd77f1d4e58f2add25e1e91449d8f6813d12ef0a29b0?inline=true)

1. By default, you can already enter the minimum stay value for Weekday and Weekend.

2. If you prefer to have different minimum stays when checking in on the different days of the week, select the Day of Week option.

### Minimum **Stay Recommendation Engine
**
In case you want to setup your custom minimum stay rules, you can select the "Custom" option. If you need guidance on what the market data is reflecting, our **Minimum  Stay Recommendation Engine** provides data-driven suggestions for short-term or midterm rentals based on your hyper-local market.
- Click **“Help me choose minimum stays”** to generate recommendations.
![image](https://help.pricelabs.co/galleryDocuments/edbsne15575e820e593eccc407fa498a69e1e83b273d4f8d25327aa8d379cf7d6f5047e88d745f764858fd5361dd401cbf9c9?inline=true)

- Select if you are setting up your listing for Short-term or Mid-term and click Go.
![image](https://help.pricelabs.co/galleryDocuments/edbsne7cc1b4082ed3c246f2194c5460a557e0294ddee0f90466d6985881582116a56e33df2285b24c2756659a7f1d230d61e?inline=true)

- View recommended minimum stays. Clicking **Apply and Customize** populates the recommendation in the Minimum Stay Settings so you can save the changes or edit further before saving.
![image](https://help.pricelabs.co/galleryDocuments/edbsnba07195741f14222b1af644f0727d079cdec789668bb7ae5182c9e0c2cbd6c9c56a98881959046a6e29a8ed7ecdf6740?inline=true)

**Watch the tutorial** on [**Suggested Seasonal Minimum Stay Settings**](https://youtu.be/DD1jo7_os8M?feature=shared).
**Click here to learn more** about the **Minimum **[**Stay Recommendation Engine**](https://help.pricelabs.co/portal/en/kb/articles/introducing-data-driven-dynamic-minimum-night-recommendations).

### Minimum Stay Profiles

There are two options:

1. **Use an Existing Min-stay Profile
**
  1. If you have a saved profile, you can select it directly without re-entering details.

2. **Create a New Profile
**
  1. Click **"+ Create Profile"** to define a new profile tailored to your needs.

You can watch the guide at [**How to create and apply Minimum Stay Profiles?**](https://youtu.be/nH-VzYmBDDY)
### Set Custom Minimum Stay
Please note that you will need so set all for either weekdays and weekends or Day of Week, depending on what you selected.
### 1. Default Minimum Stay

1. This is the default setting that will apply to all dates unless an exception is specified using one of the special rules. You can select from three options:
  1. **Fixed** (most common) – Set different minimum stays for weekdays and weekends or Day of Wee

    1. ![image](https://help.pricelabs.co/galleryDocuments/edbsndc8a3775b5ec221603d6f7596b34a290b5a79db62735bb014ce83b0b6bae0606c2ecf65dfae6eac13d3a9d3c6d38a423?inline=true)
    2. ![image](https://help.pricelabs.co/galleryDocuments/edbsn4ff16b67cfa3a84f51311357f9d07e3dd2e6aec134035991245c944b6ec21a51357485d628c6eb27cbf1930c841cdd26?inline=true)

  2. **Booking Value** – Ensures bookings meet a minimum revenue threshold. If the value entered is 300 (in the same currency as the listing), the system will calculate a minimum stay for the check-in date, ensuring that no booking generates less than 300 in revenue.

    1. **Example: **For five consecutive dates with prices of **100, 200, 150, 100, 200**, the minimum nights would be:

      1. **2 nights** for **100 + 200
**
      2. **2 nights** for **200 + 150
**
      3. **3 nights** for **150 + 100 + 200
**
      4. **2 nights** for **100 + 200
![image](https://help.pricelabs.co/galleryDocuments/edbsn056846726296ae880c162e7b463d7e62be29beb556b4cfb021cb3834718f9213220bd460db5fc08f9701068559ec98b0?inline=true)**

  - **None (rarely used) **– Disables minimum stay rules, preventing special rules from being applied.
    - This option is not always available. You can simply turn of Minimum Stay Settings or reach out to support@pricelabs.co.
    - You won’t be able to save any of the special rules (e.g., last-minute, orphan, or far-out bookings).

    - If you have existing settings for these rules, they will still apply unless turned off. We recommend disabling these rules if you select **None**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnda399e56ee7416f41faa15760e813952aa3e0b0d87397ff1620db1c3dbf03e2ef11642f67a46b10a398ece07694dc7d3?inline=true)

### 2. **Minimum Stay for Orphan Bookings**

- You can configure your settings so that any minimum night rules are overridden if the default minimum stay is longer than an orphan gap between bookings. For example, a 2-night gap will not be adjusted if your default minimum stay is set to one night.

- To enable this feature:

  - Ensure a **default minimum stay rule** is in place, as it determines the gap length.
  - Choose from several options in the dropdown menu, which are activated only if the minimum stay needs to be reduced to fit a booking into the gap:

    - **Length of Gap**: For gaps of a specified length (e.g., 1 to 4 days), the minimum stay will be set to match the length of the gap.

      - **Example:
**
        - For a 3-day gap, the minimum stay will be set to **3 nights.
**
        - If you’re using a **value-based default minimum stay**, the daily rates for the orphan period will adjust to meet the required booking value.

          - ![image](https://help.pricelabs.co/galleryDocuments/edbsn2120ebf542830434bcb8292c2ad14f729296187fdc9cbd68ff921070f8cc47565cc493818aece4f7ed48bece34f66ee6?inline=true)

          - ![image](https://help.pricelabs.co/galleryDocuments/edbsn094bbe11ec2f2e30a1400bf7e1a3a0db2ed8017f031b213dc597de6be3673fa5a54773cbfab5e2fb159341d37ef48bd3?inline=true)

    - **Length of Gap - 1 or 2**: For gaps of a specified length (e.g., 1 to 4 days), the minimum stay can be set to one or two nights shorter than the length of the gap.

      - **Example:
**
        - For a 4-day gap, the minimum stay could be set to **2 or 3 nights**, making it easier to fill the gap with shorter bookings.
        - Note: A 1-day gap will always remain at a **1-night minimum stay.
**
        - If you’re using a **value-based default minimum stay**, the daily rates for the orphan period will adjust to ensure that the shortest stay meets the required booking value.

    - **Choose a number**: If the value in the box is set to **1**, a **1-night minimum stay** will be applied to all days within gaps of **1 to 4 days**. 

  - You can apply the same number of gap nights to multiple rules across different day ranges for added flexibility and consistency.

### **3. Minimum Stay for Last Minute Bookings**

- You can define a minimum night requirement and specify how many days in advance it should become active.
- **Example**:

  - Set a **1-night minimum** for weekdays and a **2-night minimum** for weekends within the next **7 days**.

    - ![image](https://help.pricelabs.co/galleryDocuments/edbsn02e18f5d0ba36dcdfb6b5aaeedc91a024bcd82c2642f6dfac831a1408b8541586013e4c991b341293ed6c1633eb43938?inline=true)

  - Or, set a **1-night minimum** for Monday to Wednesday, **3****-night minimum** for Thursday and Friday and **2****-night minimum** for Saturday and Sunday within the next **7 days
**
    - **![image](https://help.pricelabs.co/galleryDocuments/edbsn4a183c54824ed7ffdd90f668cf39d15151828fc999f571e373b725e8f498bbe8d1e3de56dc3899bfce55e8b7cc0d6ef1?inline=true)**

- Helps secure shorter last-minute bookings.

- You can configure up to **three last-minute minimum night rules**.

### 4. **Minimum Stay for Far Out Bookings**

- You can define a minimum night requirement and specify how far in advance it should apply.
- **Example**:

  - For bookings **180+ days out**, set a **5-night minimum** on weekdays and **7-night minimum** on weekends.

    - ![image](https://help.pricelabs.co/galleryDocuments/edbsnba07195741f14222b1af644f0727d07992c76976e441eab7926ca834ab878a80ef3ab398622a6cefe6837e50551ff86c?inline=true)

  - Or, you can set **5-night minimum** for Monday to Wednesday, **7-night minimum **for Thursday to Saturday, and **3-night minimum **for Sunday.

    - ![image](https://help.pricelabs.co/galleryDocuments/edbsn431837faf14f8e9c104734548328dd063f06416e0fdd4fcc5cc57d9efc87727e5f19a34f5e930cff4866cb7c89bf281d?inline=true)

- Helps fill the calendar with longer bookings while allowing shorter stays closer to check-in dates.

### 5. **Minimum Stay for Adjacent Bookings**

- These settings let you adjust the minimum stays for dates before and after existing bookings. They are specifically designed to accommodate shorter bookings when they do not create a gap night. 

  - **Adjacent bookings BEFORE an existing booking/block**: These settings allow you to define the types of bookings you’re willing to accept before an existing booking or blocked date.

    - Example:

      - A 2-night booking is acceptable if it begins 2 nights before an unavailable date, ensuring that no gap days are created.![image](https://help.pricelabs.co/galleryDocuments/edbsn4ff16b67cfa3a84f51311357f9d07e3db54b7c64eaf9e80d46a8e17c4766a6785c7370f3aeaca674cc128c9cef23c109?inline=true)

  - **Adjacent bookings AFTER an existing booking/block: **These settings allow you to define the types of bookings you’re willing to accept after an existing booking or blocked date.

    - Example:

      - A 2-night booking is acceptable if it begins 1 nights after an unavailable date, ensuring that no gap days are created.
![image](https://help.pricelabs.co/galleryDocuments/edbsn094bbe11ec2f2e30a1400bf7e1a3a0dbfa1fda7f6d25696d219f0eb36fe987e9ae4d1a1ec54ee36dac47096d354d3f25?inline=true)

- They can be used to **prevent orphan gaps** from being created after a booking.

- You can specify if shorter bookings are acceptable, provided they do not result in a gap.

- **Tip:** For more details, refer to our article on **[Preventing Gap Creation Using Minimum Stay Settings](https://help.pricelabs.co/portal/en/kb/articles/preventing-gaps).
**
- You can add the same number of minimum nights to multiple rules for different day ranges.

### 6. **Lowest Minimum Stay Allowed**

- This option functions similarly to a minimum price but applies to minimum stays.

- It has the highest priority among all rules and **ensures that the minimum stay cannot be reduced below this value**, even with **Date Specific Overrides**.

- It’s particularly useful for listings requiring a higher minimum stay, as it prevents group customizations or overrides from lowering the minimum stay below the set threshold.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2780054cce9d975600ee086c04453d45dfe718ce5864c6c6538d9d4738917cb884c18251e1d0435f253e9d7f1ff2e2d6?inline=true)
![image](https://help.pricelabs.co/galleryDocuments/edbsnba1ae459d0958ffc861642732bbfba1569be161df0d2d37642b7be56453c346310a684217f4c3bcf553c793220b35616?inline=true)

### 7. **Advanced Features (Available by Request)**

- Some advanced settings are **available upon request**. Feel free to contact our support team to enable them for your account.

- **Allow Min-Stay Increase:**

  - This feature permits minimum stay increases through **Orphan **and **Adjacent **rules. Users with this setting will see a checkbox at each rule level to enable minimum stay increases.

- **Don't Overwrite Date Specific Overrides:**

  - This option ensures that Orphan Minimum Stay settings **do not reduce the minimum stay **when a Date Specific Override is in place. Users with this customization will see a checkbox applicable to all Orphan Minimum Stay levels.

## Minimum Stay Restrictions for Specific Dates or Events
As always, you can override custom settings for specific dates using [**Date Specific Overrides**](https://help.pricelabs.co/portal/en/kb/articles/date-specific-overrides). To set a **minimum stay override**, a listing must first have a **default minimum stay setting** in place.

1. Setting a minimum night requirement with DSOs will override all regular rules, except for the **Orphan Day Minimum Stay** setting.

  1. **Example**: If you set a 4-day minimum stay for certain dates and two bookings create a 2-day gap, the orphan day rule will still apply, allowing you to accept a booking for the gap.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8f1ca6203fb8633392f9850fbea40a8ff49302f22edb932cd39380a138b9486187496bae6c95ec7219fc3b1f378cd7ab?inline=true)

2.

After setting up the rules, you can view the **minimum night setting** on the calendar, displayed at the **top left of each date. **Hovering over a specific date will show the reason behind the assigned minimum night value, providing clarity on how the rule was applied.
![image](https://help.pricelabs.co/galleryDocuments/edbsn4ac7c1e1b8a301a736712ae78c2b44dfa1cb2710d9bc8bdcb294e882c6c925214d78ac9cdf31fb98f202e66acfbcf865?inline=true)

## Group and Account Level Minimum Stay Restrictions

1. You can also apply minimum stay settings to specific groups of listings or your entire account through the **Customization page** (**Dynamic Pricing > [Customizations](https://pricelabs.co/customization)**).

  1. **Account-Level Rules:** These will apply to all listings by default.

  2. **Group-Level Rules:** Apply to specific groups of listings.

  3. **Individual Listings:** For listings requiring unique rules, you can override group or account-level settings individually, as described earlier.

  4. **Important Notes:
**
    1. When minimum-night settings are applied at multiple levels, only the **most specific level** (e.g., individual listing) will take effect.

    2. Minimum-night settings are **all or nothing**, meaning rules from different levels cannot combine (e.g., you cannot mix customizations from account-level and group-level rules).

    3. If you choose the option PriceLabs Recommended on the Group or Account level, you will have the option to review the price recommendations for each listing by clicking **Review Recommended Stay Settings** and selecting the listing from the dropdown.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc12f6d0afaf07bf2a48c22bb853538bac398bff360588ff46889a60ba7bca41afb205eed83a079001970c9e3c8b252bf?inline=true)
    4. For a detailed explanation of the hierarchy, refer to **[this guide](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy).**

## Hierarchy of Minimum Stay Restrictions

Managing minimum stay restrictions is a critical part of optimizing bookings and reducing unoccupied gaps. However, with multiple rules and customizations available, it’s essential to understand how they interact and which ones take priority in specific scenarios.

Priority (highest to lowest):

1. **Lowest Minimum Stay Allowed
**
2. **Orphan Day Minimum Stay
**
3. **Date Specific Override Minimum Stay
**
4. **Adjacent Day (After Booking) Minimum Stay
**
5. **Adjacent Day (Before Booking) Minimum Stay
**
6. **Far Out Minimum Stay
**
7. **Last Minute Minimum Stay
**
8. **Default Minimum Stay**

Example:

- If a **Last Minute Day** is also an **Orphan Day**, the **Orphan Day rule applies** (higher priority).

## Note on Orphan Day Rule

1. The **Orphan Day** customization takes precedence over all other rules, provided it does not increase the minimum night setting for a given day.

2. **For example:
**
  1. **Last Minute Minimum Nights**: 1 night (within 10 days)

  2. **Orphan Gap Rule**: "Length of Gap" for gaps of 1-3 days

  3. For a **2-day orphan gap** within the next week, the **Last Minute Rule** of 1 night would apply instead, as it is lower than the **Orphan Gap Rule** of 2 nights.

## PMS-Specific Notes

Before proceeding, please review the following notes to ensure compatibility with your property management system (PMS):: 

1. **Lavanda, Lodgify, Stays, VRM, and Yield Planet:**
Minimum stays must be set in PriceLabs; otherwise, syncing will fail. This also applies when uploading rates using the PriceLabs extension.

2. **Airbnb, Guesty, and Tokeet:**
PriceLabs will overwrite any existing minimum stay settings with those configured in PriceLabs.

3. **Beds24:**
Ensure that the minimum stay in Beds24 is set to **1** or **none** under:

  1. **SETTINGS > PROPERTIES > ROOMS > SETUP**, and/or

  2. **SETTINGS > PROPERTIES > ROOMS > OFFERS.**
If not configured, PriceLabs minimum stays will not appear in the Beds24 rates tape.

1. **Vreasy:**
If no minimum night requirement is sent from PriceLabs, all minimum stays will default to **1 night** in Vreasy.

2. **Kigo and Maxxton:**
Minimum stay features are not currently available for these systems.
