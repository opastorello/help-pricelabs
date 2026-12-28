---
title: "How to Integrate PriceLabs with Vrbo"
permalink: "vrbo"
article_id: "388498000030076033"
source: "https://help.pricelabs.co/portal/en/kb/articles/vrbo"
category: "dynamic-pricing/integration/t-z"
updated: "2026-09-13"
created: "2021-03-01"
tags: "vrbo reconnect, reconnect, homeaway, bookabach, fewo direkt, stayz, abritel, re-connect, delta push, vrbo"
---

# How to Integrate PriceLabs with Vrbo

PriceLabs can send **daily ****rates**, **minimum stay requirements**, **check-in/check-out restrictions,** and **weekly and monthly discounts** to Vrbo for up to 365 days in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. **Ensure you're not using a PMS/Channel Manager:** To verify if your Vrbo listing is linked to a PMS, navigate to your Vrbo Calendar. If it's connected, you’ll see a message as shown below.

![image](https://help.pricelabs.co/galleryDocuments/edbsne51bf9ee5b28bc946b49a10b20e9e881d8e8bd8799064998acf3633c4ddc1b2916b35e9aac75ad358864fd5b45e9743f?inline=true)

  1. If your Vrbo is already connected to a PMS or Channel Manager, you will need to connect your PMS or Channel Manager to PriceLabs instead. The data flow will then be **PriceLabs → PMS/Channel Manager → Vrbo**.

## Step 1: Import Using the VRBO Chrome Extension
To import your VRBO listings using the Chrome Extension, follow these steps:
Want to watch a video instead? [**Click here**](https://www.youtube.com/watch?v=nBUngsOEe2I) or [**here**](https://www.youtube.com/watch?v=ds2PqgTNNBM).
1. Install the **PriceLabs - Vrbo Reconnection** extension to your **Chrome browser**.

  1. Access the **VRBO Chrome Extension** here: [**https://chromewebstore.google.com/detail/ookjdpaflelijjpjhdojedmhldglenmh?hl=en-US&utm_source=ext_sidebar**](https://chromewebstore.google.com/detail/ookjdpaflelijjpjhdojedmhldglenmh?hl=en-US&utm_source=ext_sidebar)

  2. Click on "**Add to Chrome**"

![image](https://help.pricelabs.co/galleryDocuments/edbsna853d036a3eaffcdc736f5e1f014c61eb75dac87c8ca586b87c1f541dc13cc0812bf42f3ccbcfdd6f7c21dc6d184dad9?inline=true)

  3. Then click on "**Add extension**" from the pop-up

![image](https://help.pricelabs.co/galleryDocuments/edbsnffbfb727486275463d199d06b2d30597408320bcdc19abbdd1300b3e57f3015557ee19d35997fcb39c3d54b51d7e4909?inline=true)

2. Log into PriceLabs.
3. Open another tab on the same browser and log in to your Vrbo account.

4. Navigate to your [Vrbo Account Setting Page](https://www.vrbo.com/p/account-settings/account) then click on the puzzle icon ![image](https://help.pricelabs.co/galleryDocuments/edbsna64bda96959e4e233f177491b4dfefeb77380af77151041c3594bfb54a5303db58ba06a64290c0c8d6aaa23bb4cdb38a?inline=true) (Extensions icon) on the chrome bar and click on the **PriceLabs - Vrbo extension

![image](https://help.pricelabs.co/galleryDocuments/edbsn0e5630994f408de579749e65b18ed7500536fc18ff1cad0f70bd9930cbe89b5076d57d732bc7a3039217dd3425e65bd2?inline=true)

**
5. Click on "**Connect My Account**"

![image](https://help.pricelabs.co/galleryDocuments/edbsn8535520aea7a2770a876a95a92d549dcd6a68ed0f30ff4ee1edc69e7c714434b6d2b842e5d2e5e999613b6d054a9ef7e?inline=true)

6. Once connected, your Vrbo listings will appear in your PriceLabs dashboard

## Step 1 if Connecting Many Accounts: Import Using VRBO Extension

1. Allow the VRBO Extension in Incognito
First, we need to allow the extension to work in incognito.
  1. Open Chrome Extensions (Manage Extensions).
![image](https://help.pricelabs.co/galleryDocuments/edbsn9c2e5df35628503a3cfd8d529d0be0e6c2b9c0ddc242354ddcfa4ca7544f6d771f3e601eaccef3dd064e4d5d82896020?inline=true)

  2. Find the PriceLabs VRBO Extension.

  3. Click on Details.
![image](https://help.pricelabs.co/galleryDocuments/edbsn9912e4c94ccd8d947bafa5bee607ba78dad54b1076b2c8419c2ec2aee73aa8f92bdb84bed2ae9c817bed2b31fc5cf2b1?inline=true)

  4. Turn ON the button that says “Allow in Incognito”.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8159b408c4bc4377c9a41e39f61880b7a2a0767572400929fe3153b2771221a5f8606838f3e3cab1938b4095e540aefa?inline=true)

2. Open Incognito Window

  1.  Open a new Incognito window.

  2. Open two tabs:

    1. Tab 1: Log in to your PriceLabs account.

    2. Tab 2: Log in to your VRBO Owner account

      1. Tick “Keep Me Signed In” while logging in.

3. Connect the Account

  1. Go to the VRBO Owner settings page.

  2. Click the extension icon (the small sticker icon).

  3. Click Connect My Account.
![image](https://help.pricelabs.co/galleryDocuments/edbsn390fdf3e644997c96b1bd13231f7a8463c414c5933142aee848ec4070a52790653e8dcd052ce58bc1db94ca1799ebad3?inline=true)

  4. You will be taken to the PriceLabs page.

4. **Important Step**

  1. Close the incognito window directly

  2. Do NOT log out of the VRBO account (This step is very important.)

5. Connect Another VRBO Account

  1. If you have another VRBO account:

  2. Open a new incognito window again.

  3. Log in to PriceLabs in one tab.

  4. Log in to the next VRBO account in another tab.

  5. Repeat the same steps above.

## Step 2: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

  1. Due to Vrbo restrictions,** updates can take up to 40 minutes per listing**.  

4. Check your Vrbo account to verify updates:
  1. Your PriceLabs **rates **and **minimum stay requirements **will appear on the **Vrbo calendar** as shown below:

![image](https://help.pricelabs.co/galleryDocuments/edbsn66246c65aa753ad7689dbb5fc64b93068ef3fbe2ea092597bed354201494965e9006c425a9f94dbe7c64e23df2aadd68?inline=true)

  2. To display your minimum stay requirements on your Vrbo calendar, open the "**Show or hide**" dropdown and **turn ON** the "**Minimum night stay**" toggle

![image](https://help.pricelabs.co/galleryDocuments/edbsn55d2fbee5239acec51e7b028b6e2f8b26f3cb5db43ecc905921b1e72ee2ab7cbca0ef9ab8f5d060f422892bd09b9e9d4?inline=true)

## Additional Setup Options/Features Supported

### Syncing PriceLabs with other channels e.g. Airbnb and Houfy

If you're connecting Vrbo and other channels, like Houfy and Airbnb to PriceLabs, calendars won't sync between them. To block booked dates across platforms, set up an **iCal connection** between Vrbo and Airbnb. Check our **[blog for a step-by-step guide](https://hello.pricelabs.co/syncing-your-airbnb-and-vrbo-calendars-using-ical/)**.
### Mapping Listings

To **avoid double billing**, map your listings across channels by following **[our mapping guide](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings#How_to_Map_Listings)**. If you're using PriceLabs' **estimated base price**, set a base price for the **parent listing**, as ***estimated prices don’t transfer*** to child listings.
### Pricing Offset

Once mapped, use the **pricing offset** to adjust for commission differences. Set your **pricing offset customization** and **check-in/out restrictions** for **Vrbo at the account level** from the **Customizations Page** to apply the settings to all listings at once.
### Rounded Pricing

Vrbo rates are rounded to the **nearest 5** by default. To match rates across platforms (e.g., Airbnb), enable rounding for the other listings. Check our **[step-by-step guide here](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing)**.
### Vrbo Delta Push Implementation

To reduce API calls and ensure smooth integration with Vrbo, we use **Delta Push**. With this process, rates are only updated if the new calculated rate differs by **$5 or more** from the last pushed rate.

For example:

- **Jan 1:** Price for **Jan 5** is **$100**.
- **Jan 2:** New calculated price for **Jan 5** is **$104** → No update (difference is less than $5).
- **Jan 3:** New calculated price for **Jan 5** is **$108** → Update pushed (difference is $8).

This helps prevent unnecessary updates while keeping pricing accurate.

### Pricing for unavailable dates

We **do not** update prices for **unavailable dates** on Vrbo. If a date is unavailable on Vrbo, its rate will not be updated.

# Reconnecting Your Vrbo Account

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**Airbnb/Houfy/Vrbo**" and choose **Vrbo** from the dropdown.

4. Select "Connect to your VRBO Listing using Chrome Extension" 

5. Click "Connect with VRBO"
![image](https://help.pricelabs.co/galleryDocuments/edbsne05d957583c410827f1a36166c3ccf9e15bd4a8662d94634be654d647f9084b8ec253df35f8466e98e02bb28d03adc16?inline=true)

## When to Reconnect your Vrbo Account

### Prices Not Matching After Successful Sync

If you notice that your prices in Vrbo does not match your PriceLabs rates after a successful sync, this may be due to **Vrbo Rate Automation**. To resolve this, ensure that **Vrbo Rate Automation** is **turned OFF**. Here's how:

1. On your Vrbo account, go to MarketMaker™

2. Select Rate automation **→** Settings **→** Turn off rate automation on the side panel

3. Choose a reason for deactivation then save your changes.

### Update Listing Information

Any changes made to your listing details—such as the name, address, or number of bedrooms—must first be updated in Vrbo. These changes will not sync automatically to PriceLabs. After updating in Vrbo, reconnect your account in PriceLabs to ensure the changes take effect.

### Import Newly Added Listings

When you add a new listing in Vrbo, it won’t automatically appear in PriceLabs. To import it, go to **"Add/Reconnect Listings"**, then select **"Reconnect Existing Account"** instead of entering your credentials again. This refreshes the connection and brings in newly added listings without affecting your existing setup.

### Listing Not Syncing Or After Changing Vrbo Password

 If you are experiencing a sync error or you changed your Vrbo password, select **"Connect New Account"** and enter your current credentials. This step is necessary to maintain a secure and active connection between Vrbo and PriceLabs.

# Next Steps

✅ Review pricing and rules regularly.✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Vrbo integration should run smoothly!
