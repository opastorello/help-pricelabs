---
title: "How to Integrate PriceLabs with ZaK (Wubook)"
permalink: "how-to-integrate-pricelabs-with-zak"
article_id: "388498000133331704"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-zak"
category: "dynamic-pricing/integration/t-z"
updated: "2025-12-19"
created: "2023-06-02"
tags: "zak, wubook"
---

# How to Integrate PriceLabs with ZaK (Wubook)

PriceLabs can send **daily ****rates**, **minimum stay requirements**, and **check-in/check-out restrictions** to ZaK for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Before You Start

Before proceeding with the integration, keep the following in mind:

1. Each property in Zak has a **unique API key**, which is required to import its rooms into PriceLabs.

  1. Because of this, if you have multiple properties or hotels in Zak, you must **import each one separately**.

  2. As a result, each room within a property or hotel will be created as a **separate listing** in PriceLabs.

## Step 1: Prepare Your ZaK Account

1. Log in to your ZaK account.

2. Set up rates in ZaK

  1. Navigate to **Products → Rates
**
![image](https://help.pricelabs.co/galleryDocuments/edbsnfcf99f4d9fe7e933a54d8d4707f16322afa7f173f4e9599c8b7949696e746b29d9b667f3202121a72f25f0d1f8e49631?inline=true)

  2. Under the **Rates **section, locate the "**Standard**" rate and confirm the assigned **currency**

![image](https://help.pricelabs.co/galleryDocuments/edbsna0a8a27615877a8e5578f4ef26defd4092f5d08aa807d385f0ddaf7c36500be3f8ec2d655e7c34c72b9ccf62faa6e90b?inline=true)

  3. [Optional] If the currency is incorrect, click on the ![image](https://help.pricelabs.co/galleryDocuments/edbsnfcf99f4d9fe7e933a54d8d4707f16322659a35fc3416b0bad485896176615c68e4dc2e85691be4c81955752056e53132?inline=true) button , update the currency and click **Save**

![image](https://help.pricelabs.co/galleryDocuments/edbsnbbd006e48b30ca56d662f1aed5bc3344ec944c69279834016ac6dd482a2ad4a18eb183f79d378e67bef50e04ac1e3943?inline=true)

3. Define **default rates** for your rooms in Zak

  1. Navigate to **Products → Rooms**

![image](https://help.pricelabs.co/galleryDocuments/edbsnc7ca6ea99ac50fcad890b65c97b56d80f61194337fcc3ada6b2a177093bbca596c9c8ddce9b7166ca7fa4095a31296c3?inline=true)

  2. Set up a **default rate** for your room and **Save
**

4. Fetch your property's **API Key**

  1. [**Optional - for importing multiple properties**] On the Zak Dashboard, click on ![image](https://help.pricelabs.co/galleryDocuments/edbsnfcf99f4d9fe7e933a54d8d4707f163224b94063473b80a27742ee8e070e6164d971c2eff8d13d9c20ae029443cc29cfa?inline=true) then click "**Switch Property"** to select the property you want to import into PriceLabs

![image](https://help.pricelabs.co/galleryDocuments/edbsn3cbcf3099f44a60b0a7e5932a027c31f9cd79a70934b5196a50ac79b73c708c1e90ac945c7c54a5740ecb3c2220f1dee?inline=true)

  2. Navigate to **Settings → Configurations → Zak API

![image](https://help.pricelabs.co/galleryDocuments/edbsn570ce0d3af8c273b3ec713260cec0d5fdd754cae74ef6c69e186e916b0357b155b7db8599ae9f996d7a41ca0f4624554?inline=true)   ![image](https://help.pricelabs.co/galleryDocuments/edbsn7ba2cf4a064bd17c0872056a6374cca2a26f2d92852377efb42f0fd024fc3691a65da599f4f60d6278fbcf01bd84cdaa?inline=true)

**
  3. Copy your **ZaK API key**

![image](https://help.pricelabs.co/galleryDocuments/edbsn23d107d48060e25423ea056ff33d3c736a3036b80d0f45bc9953e6223b57c1ca26b714302fb50bd323538d6aa446eba3?inline=true)

  4. Repeat **steps a to c** for each new listing you wish to import to PriceLabs

## Step 2: Connecting ZaK to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose **Zak **from the dropdown.

4. Enter your **Zak API Key** on the API Key field then click **Connect**

![image](https://help.pricelabs.co/galleryDocuments/edbsn6429394ba1006875533418531c1609e2f04244f38659d83af44dd5cf7b342f46374c1d97b3b6bddb4aec3c8948db6f93?inline=true)

5. Repeat steps for each listing you wish to import to PriceLabs

6. Once connected, your ZaK listings will appear in your PriceLabs dashboard

## Step 3: Update Listing Location in PriceLabs

**ZaK's API** does not provide listing locations during import. Follow these steps to update them:
1. Navigate to the **Dynamic Pricing** > [**Manage Listings**](https://pricelabs.co/mappings)
2. Click on the "**pencil**" icon under the **Location** column
3. Disable the toggle for **Allow PMS to import

![image](https://help.pricelabs.co/galleryDocuments/edbsne72b0941b9982ecf30eab0468ea7d3fe2105f7dbca9e4a13d8f0dc81e3ab1ae3437241aec6ff8dc28525d307dff11c7d?inline=true)

**
4. Move the marker on the map to the spot where you want your property to be, and the latitude and longitude of your property should change OR you can use the coordinates ([**latitude and longitude from Google Maps**](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs#Where_to_find_my_propertys_coordinates_Latitude_and_Longitude))
5. Once done, click "**Update Location**"

## Step 4: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your ZaK account to verify updates

## **Step 5: Additional Settings (Optional)**

### **Rate Plan Offset Adjustments
**

![image](https://help.pricelabs.co/galleryDocuments/edbsne4697c48ce3b45c5984a4a535b3a795efa665202db26b553e86cd8982af87695b06e1e12ce9e31253ae46b4796b89fda?inline=true)

To specify **rate offsets**, navigate to **Rate Plan Customization** in PriceLabs:

- Adjust rates as a **fixed amount** or **percentage**.
- Choose **"Price and Restrictions"** (updates both price & minimum stay), **"Price"** (updates only price), or **"None"** (skips that rate plan).
![image](https://help.pricelabs.co/galleryDocuments/edbsn887e64b09dae27ff2c78932d33197697691261e9f07a8ec38f4cfdc8a9cd56fb83ff418910f20fe390e52d0540410e8d?inline=true)

## Troubleshooting Common Issues

### Booking.com Monthly View When Connected Through ZaK (Wubook)
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. [More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.).

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-ZaK integration should run smoothly!
