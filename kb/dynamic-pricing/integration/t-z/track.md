---
title: "How to Integrate PriceLabs with Track Hospitality"
permalink: "track"
article_id: "388498000006733193"
source: "https://help.pricelabs.co/portal/en/kb/articles/track"
category: "dynamic-pricing/integration/t-z"
updated: "2025-12-19"
created: "2019-12-17"
tags: "pms integration, trackhs, tns"
---

# How to Integrate PriceLabs with Track Hospitality

PriceLabs can send **daily rates, minimum stay requirements, check-in/check-out restrictions, and length of stay** to Track Hospitality for up to **720 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Track Hospitality Account

Are you adding a new property to your existing Track Hospitality Integration? See steps on **Adding New Properties** below.

1. Log in to your Track Hospitality account.

2. Enable **Rack Rate** as your **Rate Type**

  1. Navigate to **Property Management ****→**** Rate Types
**![image](https://help.pricelabs.co/galleryDocuments/edbsn6f7ace3a16f5a9aa98821c94e5fd59701c4ff3b711964d2f284626db8351ec892ccffb98e69216d6b0db0361c4bd23c2?inline=true)

  2. Edit your Rate Type  and ensure that the **Code **is set to **RR **and the **Name **is set to **Rack Rate**

  3. Ensure this **RR rate type** is **enabled** for **all channels**
![](https://help.pricelabs.co/galleryDocuments/edbsn9914ba292337ce36ff3f2042d66063d39d7d7fba6141f25848c81395b33b3b8401de4158297c9650e80d506024fb4328?inline=true)

3. Set initial rates in Track Hospitality for the next 365 days

  1. In the left navigation column, click **Property Management**, then select **Daily Rates**.

  2. Select a **Unit **and a **Rate Type**.

    1. Changes to booking variables such as rate, minimum length of stay (MLOS), and arrival restrictions are made on a unit-by-unit, night-by-night basis to capture booking opportunities like orphan nights, last-minute bookings, or surge pricing.
    2. There are three main rate types:

      1. Rack Rate 

      2. Weekly Rate

      3. Monthly Rate

  3. Set rates for the next **365 days**.

  4. Click **Save Rates**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc149bf6ce16d13c0fd38fa7e9065a3f0d64cee77f7d3c5224f50c376cfa59e4d8751664f836ae2276d65de69506d9e9c?inline=true)

**Note:** Pricelabs requires you to use the base flat rate for their integration. Make sure that the Pricelabs channel is enabled for Rate ID 1 and that the name is exactly: Code: RR and Name: Rack Rate.

4. Ensure that the **unit type must allow unit-level rates** to be set (for listings you wish to sync with Pricelabs that are also assigned to a unit type)
  1. To do this and allow PriceLabs to successfully update rates for the unit, you have two options:

    1. Enable Unit Rates for the Existing Unit Type:

      1. Go to the assigned Unit Type and click Edit
![image](https://help.pricelabs.co/galleryDocuments/edbsncf3a664c30fbf543a83bc9388a89980566840bbddca08d23ea51de224ab93a50ef4eaa7d3fa9248d67712054fd67c8d7?inline=true)

      2. Navigate to the Reservations tab

      3. Check the box labeled "Allow Unit Rates"

      4. Click "Save Unit Type"
![image](https://help.pricelabs.co/galleryDocuments/edbsna19f8862fa8d767d4d3412263baa2c9d66d97f5596c24c8227605da1df6653bafdd2c3a7a5222ac40771463f1d5154ec?inline=true)

    2. Alternatively, you may assign the unit to a different unit type that already allows unit rates.

5. Create a **Distribution Channel**

  1. On your Track Account, navigate to **Settings **(Gear icon) → **PMS Setup** → **Distribution Channel**
![image](https://help.pricelabs.co/galleryDocuments/edbsn052c931a05e0ca0e4ae6f1c5f376f4e46d51a46cbff16efcdb5953a39d0ae8958ff26966613a96ef0290244531441f70?inline=true)
  2. Create a **New Distribution Channel**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=myc9245391469ef6943c09a126e72ebee19ef)
  3. Select the PriceLabs channel and configure:

    1. **Reservation Type**: this does need to be selected but will not affect the purpose of the channel.

    2. **Travel agent**: Does not need to be selected or filled in.

    3. Select "**all Units**" if desired. 
**Important**: if you do not wish to have all units managed with PriceLabs, you will need to go to each unit within Unit profiles to the Channels Tab and activate the channel on each Unit. 

  4. Once done, scroll down to the bottom to **save **your new distribution channel then **exit**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn33eb6dbf83503b3084d3cbb794193039b6393d4709e1c112700497ea400e6475cf403bc5b8bdb377e5775aa93d2077a3?inline=true)
  5. From the **channels dashboard**, find your new distribution channel then click on "**Edit**' to find your Channel Key and Secret, and copy them
![image](https://help.pricelabs.co/galleryDocuments/edbsne172151b6f1f4a33075961e5c1910e3ae93f3ae715d694eb84f7d829f91c3525628ad745e36fd9a0d433e293024731ff?inline=true)
**Channel Keys and Secret here:**
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=myc92747a6850958b47b2a6a38c5e04824b90)

6. Generate **API Keys**

  1.

From the **Configuration **page, navigate to **Company Set up **and select **API Keys
**
**![image](https://help.pricelabs.co/galleryDocuments/edbsn8c36a7d8acc4cbd7a727863036ab22a3c12bef5e5ee9a8e5cf55be80e7987c754979da83df355e20776c22525b181f79?inline=true)**

  2. Click on "+Server Key" and add new API Keys
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=myc925670a7c70fa448bf8ce746e07116dfc2)
  3. On the next screen, **copy the most recent Server API Key and Secret **—it will appear at the **bottom of the list** (highest ID number). 
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=myc920b2cbf2d669c4e9c9c6934be7f5f74f9)

7. Copy your **Track URL**, which can be found at the top of any page in Track. It will look like this: 
https://{{Domain}}.trackhs.com

## Step 2: Connecting Track Hospitality to PriceLabs

1. Log into PriceLabs.

2. Click **Add your listings** (if you have no listings) or **Add/Reconnect Listings** (if you already have listings).

3. Select **PMS / Channel Manager**" and choose **Track Hospitality** from the dropdown.

4. Enter your **Track Hospitality Channel Key**, **Channel Secret**, **Server API Key**, **Server API Secret**, and **URL**

  1. **Import Unit Types as Listings** - Selecting this option will import Track Units as well as Unit Types as listings, while leaving it blank will only import Track Units as Listings. See details below.

  2. **Use Track Shortnames** - Selecting this option will import the Track shortname for your listing names, while leaving it blank will import the Track name for your listing names.

5. Then click **Connect**
![image](https://help.pricelabs.co/galleryDocuments/edbsn7a9ab4cb8b21d6bf9c715166e1e4879c7487d6f0ab40841f2ed1f33066a0d00def6c7f0591fe2df26750dc7af86851fb?inline=true)

6. Once connected, your Track Hospitality listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Track Hospitality account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements** will appear on your **Daily Pricing Tool**
**![Rates11.png](https://support.trackhs.com/hc/article_attachments/360099731554/5fe408c6a8097.png)**

## Additional Setup Options/Features Supported

### Adding New Properties
To add new properties, follow these steps:
1. Add initial rates to your new property. Initial rates are needed before we can sync prices to your listing.
![image](https://help.pricelabs.co/galleryDocuments/edbsna720f4a3437f9b7a21b7dc86f819cad9f37db26ecd2ffd19d58bb39929b475445bf71289ab0c7b0a5a5d121c498150d5?inline=true)
2. Enable the access to PriceLabs channel at the unit-level if all access to properties is not allowed
![image](https://help.pricelabs.co/galleryDocuments/edbsne881b225b440041aff4262816fb557e94106659180fce82751eda3d2b9b2bec16f464843b8044c4c8cd266a188548377?inline=true)
3. Proceed to reconnect your Track account to PriceLabs under the "**Reconnect Existing Account**" option.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1bf098b3673ca112f5f1f4ce1f839cfb2bece232d3c555313e288cbd05d478187a218de11e19cf2bd356778d21f3fccd?inline=true)
4. Once connected, your new Track Hospitality listing will appear in your PriceLabs dashboard

### Importing  Unit Types as Listings

You can now choose to import **Unit Types as listings** in PriceLabs. This feature is **available by request only**—email us at **[support@pricelabs.co](mailto:support@pricelabs.co)** to enable it for your account.

It allows you to group similar units under a **Unit Type** and sync that Unit Type with PriceLabs. You can then sync prices to your channels based on whether you prefer using **Unit Types** or individual **Units**.

Once this is enabled, you will see a checkbox "Import Unit types as Listings" when connecting or reconnecting your Track account on PriceLabs using the "Add/Reconnect listings button".

### Notes:

1. **Unit Types** in Track are treated as **multi-unit listings** in PriceLabs, with the number of associated units counted as the total units for that listing.

2. Track uses a **pricing hierarchy** where prices set at the **unit level** override those set at the **unit type level**. If unit-level prices are removed, the unit type’s prices will apply. This same hierarchy applies to **restrictions** such as **minimum stay** and **check-in/check-out rules**.

3. If both **unit types** and their **associated units** are imported as listings in PriceLabs and sync is turned ON for both, we will sync rates and restrictions to both.

4. If you only want to manage and sync pricing through the **unit type**, you can choose to **turn off sync for the individual units**.

5. **Important:** Each time you re-connect or re-import your listings, you must **select the checkbox to import unit types**. If left unchecked, only the units will be re-imported.

### Reservation Data Access for Portfolio Analytics

In order to use the PriceLabs [**Portfolio Analytics**](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics) feature, you must allow PriceLabs to access reservation data in your Track Hospitality account.

1. Navigate to Channels → PriceLabs
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=9lnx78ba1485aa04542cebe8c104e9bf994d7)

2. Navigate to API Settings and set "**All reservations available**" to Yes
![image](https://desk.zoho.com/DocsDisplay?zgId=688786596&mode=inline&blockId=9lnx78be53c5e17154e0791d79b189da2d529)

**Reservation data is fetched once daily**, so you’ll be able to start using the **Portfolio Analytics** feature **24 hours after granting PriceLabs access** to your reservation data.

### Weekly and Monthly Rates

1. Define your weekly and monthly rate types in Track Hospitality

  1. **Log in** to your **Track Hospitality** account.

  2.
Navigate to **Property Management → Rate Types**.

  3. In the **Rate Types** table, check if the following codes already exist:
    - **WR** for **Weekly Rate**
    - **MR** for **Monthly Rate**

  4.
If these rate types do **not exist**, create them by following these steps:

    1. Click **“Add Rate Type”
**
    2. Enter the **Code**:
      - WR for Weekly
      - MR for Monthly

    3. Enter the **Name**:
      - Weekly Rate for WR
      - Monthly Rate for MR

    4. Set the **Number of Nights**:
      - 7 for WR
      - 28, 29, or 30 for MR (must match LOS settings in PriceLabs)

    5. Enable the **‘Is Active’** checkbox
    6. Under **Multi-Night Rate Settings**:
      - Set **Calculation Method** to **‘Nightly’**
      - Choose whether or not to enable **‘Allow Extra Nights’** based on your reservation preferences

    7. Under **Conditions**:
      - Select **‘Include All Unit (Type)’** to apply the rate to all units
      - Or manually select specific units from the dropdown

  5. **Click Save** to finish setting up the rate type.

2. Reach out to our support team at [support@pricelabs.co](mailto:support@pricelabs.co) to enable '**Length of Stay (LOS) for Track**' on your PriceLabs account.

3. Once LOS is enabled, set up your **Weekly and Monthly discounts** in **PriceLabs** using the **Length of Stay (LOS) Pricing Adjustment** feature. To successfully push **WR (Weekly Rate)** and **MR (Monthly Rate)** to Track via PriceLabs:
  - **LOS must be set to 7** for WR, and **28, 29, or 30** for MR.
  - **Only these specific LOS values** will be used for pushing WR and MR—**all other LOS values will be ignored**.
  - If you define **multiple LOS values** for MR (e.g., 28, 29, and 30), **PriceLabs will use the first matching entry**.

**Example:**

If your LOS pricing is set up as follows:

  - **≥7 nights** — Weekly Discount
  - **≥29 nights** — Monthly Discount
  - **≥30 nights** — Monthly Discount

PriceLabs will apply:

  - The **≥7 nights** discount for WR
  - The **first matching** MR discount, which is **≥29 nights**
  - The **≥30 nights** discount will be **ignored**

Make sure to structure your LOS pricing accordingly for accurate rate syncing.

********************

| >=1 | 10% |
|---|---|
| >=3 | 0% |
| >=7 | -10% |
| >=29 | -20% |
| >=30 | -25% |

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-Track Hospitality integration should run smoothly!
