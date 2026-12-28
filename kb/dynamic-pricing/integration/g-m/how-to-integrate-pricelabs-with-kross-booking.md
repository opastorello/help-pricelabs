---
title: "How to Integrate PriceLabs with Kross Booking"
permalink: "how-to-integrate-pricelabs-with-kross-booking"
article_id: "388498000009451487"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-kross-booking"
category: "dynamic-pricing/integration/g-m"
updated: "2026-09-28"
created: "2020-03-30"
tags: "crossbooking, krossbooking"
---

# How to Integrate PriceLabs with Kross Booking

PriceLabs can send **daily rates** and **minimum stay requirements** to Kross Booking for up to **540 days** in advance.
## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your Kross Booking Account

1. Log in to your Kross Booking account.

2. Request PriceLabs activation via ticket in **Help center → Support request**

3. Once the Kross Booking team confirms that PriceLabs is activated, access your Kross Booking account

4. Enable ONLY ONE master rate plan for PriceLabs
  1. Navigate to **Channel Manager → Rates configuration → PriceLabs Rate Configuration**

![image](https://help.pricelabs.co/galleryDocuments/edbsn5542caf330c996754eb7a165ae41f547e42911b8ba3133a518d5d35c3fa4d00cd2f02f3d9d51ca22a2729451dcf1d07f?inline=true)

  2. Assign **the same rate plan** to all listings you wish to import to PriceLabs

![image](https://help.pricelabs.co/galleryDocuments/edbsn9357936883c90d96ff4a646ea4253e266053929fc1c21054b442fd211e7c5402addbd53cfa5d35702101e5ab84e8e86f?inline=true)

5. Ensure the coordinates are set for all units
  1. Navigate to **Configuration ****→ ****Housing Units ****→ ****Typology**

![image](https://help.pricelabs.co/galleryDocuments/edbsn7720780e461530808acbc96d35e8dc641d0fbbdfa13603ef8c3ab91a03c48a448aeeca22cbaf821facde91b952f2ace8?inline=true)

  2. Click on +New Typology to add new types or click on the **blue arrow** next to one of the types

![image](https://help.pricelabs.co/galleryDocuments/edbsnf6d3c162041f6dc5ee4e678fd022ac644c52bf57524557b52aacc7bf9373f57057cb953873018ba9f1539557faa2d7e5?inline=true)

  3. Under position, set your property address then click on the map to get the coordinates

![image](https://help.pricelabs.co/galleryDocuments/edbsn7720780e461530808acbc96d35e8dc64a4f6f43f29c0e7f50af1d6a4be52a7220e111d8171bf7281b22723f5bd13cf3a?inline=true)

6. Fetch your **Hotel ID**. This appears on your Kross Booking url : [https://sandbox-pricelabs.krossbooking.com/
](https://sandbox-pricelabs.krossbooking.com/)
7. [Optional] If your KrossBooking account is multi-structure, fetch your **Account ID** under substructures.

![image](https://help.pricelabs.co/galleryDocuments/edbsn03392db0e57882a43e1cbf9dc5c7ad0a09aec50856c4dc3719bd0ec88efb32715a6b8277e61975d0793ac3f7c1673297?inline=true)

## Step 2: Connecting Kross Booking to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Kross Booking **from the dropdown.

4. Enter your **Kross Booking Hotel ID** in the Hotel ID field
5. [Optional] Enter your **Account ID** if you have multiple hotels in your account and need to import a specific hotel to PriceLabs

![image](https://help.pricelabs.co/galleryDocuments/edbsn03392db0e57882a43e1cbf9dc5c7ad0af74d68b37093599ee4801eefb5b5a7fdf90226070abe6534e3c7c951d7e25fbe?inline=true)

6. Click **Connect**

7. Once connected, your Kross Booking listings will appear in your PriceLabs dashboard

## Step 3: Set PriceLabs as the Master Channel in Kross Booking

1. Log in to your Kross Booking Account

2. Navigate to** Channel Manager → Derivations → Derivation between channels**

![image](https://help.pricelabs.co/galleryDocuments/edbsn3d6af1dddf529bf7bfb7d0fa3b6d6100f544386dec90a3e020d76918c8ae9030c3e391ac9343649ee563ca4a99fb749f?inline=true)

3. Set PriceLabs as the Master channel for all other channels

![image](https://help.pricelabs.co/galleryDocuments/edbsn000c406be519d5ecda8466b7ed251172d7b5c60f86d9f4f82394286027433d9bb24bade84988aee845386b8cf44b2f38?inline=true)

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

  1. It may take a few hours for **PriceLabs rates** to update in Kross Booking

4. Check your Kross Booking account to verify updates

  1. Your PriceLabs **rates **and **minimum stay requirements **will appear under **Channel Manager → Availability and prices panel** as shown below

![image](https://help.pricelabs.co/galleryDocuments/edbsna001d68081ed70e6b689e42757b609c0b92916f3b466e4828f5deae31335c96092b6a720bf4a2652b4171d5032191a25?inline=true)

## Additional Setup Options / Features Supported

### Blocked Dates

To ensure **PriceLabs** recognizes blocked dates, set up a recognized blocked status in Kross Booking. Here's how:
1. Navigate to **Configuration → Housing Units → Booking Status

![image](https://help.pricelabs.co/galleryDocuments/edbsn946310b9a522af1172fba46563be42084dae6d6ec46d762d4fa126d76c6ae7b4fed8ac70868863e14d4c6f22759b7b95?inline=true)

**
2. Click on +New to add a new status

![image](https://help.pricelabs.co/galleryDocuments/edbsn95db29c2ac0eeafbec14d27cfb5889a2343c81e6192609005e4cc29d66f7c51b177f14613a562531c3e69c797f371756?inline=true)

3. Enter one of the following **recognized statuses** on the **State **field then click **Save**

  1. closed
  2. blocked
  3. owner
  4. block
  5. blocke
  6. chiuso
  7. propri

  8. blocco

![image](https://help.pricelabs.co/galleryDocuments/edbsnae7da1fc83dd68a29ecb07529a6573ad1f65a7db294806472897047bfc24c247b064a0c64bb463ee85e85a9b76bee418?inline=true)

## Troubleshooting Common Issues

### Prices Not Matching

If prices in **Kross Booking** are not matching PriceLabs, keep these in mind:

1. **PriceLabs updates Kross Booking only ONCE DAILY. **Prices may not appear immediately after changes so give it some time to reflect.

2. Ensure that **only one** rate plan is assigned to **PriceLabs** to enable syncing. Navigate to **Channel Manager → Rates configuration → PriceLabs Rate Configuration** to confirm.
If prices are still not matching after confirming the above, follow these steps:

1. Navigate to **Channel Manager → Availability and Prices Panel**.
2. Click the PRIORITY PL button to prioritize retrieving **PriceLabs rates** in the Kross Booking queue.

>

![Warning](https://static.zohocdn.com/zoho-desk-editor/static/images/caution.png/)As this is a special command, use this feature sparingly, as it would render the button useless.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8a96a42e6160f7f6fe82b7af60176cb0ef3833d826285e7e519108850b1ce0c721901bbc82f5a86f4840c84e36932432?inline=true)

![Notes](https://static.zohocdn.com/zoho-desk-editor/static/images/file.png/)**Note on Minimum Stay:** By default, PriceLabs syncs **both minimum stay (minstay) and minimum stay on arrival** to Kross Booking. If you'd prefer us to sync **only minimum stay on arrival**, please reach out to us at [support@pricelabs.co](mailto:support@pricelabs.co) and we can configure this for your account.

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Kross Booking integration should run smoothly!
