---
title: "How to Integrate PriceLabs with NewBook"
permalink: "newbook"
article_id: "388498000011697059"
source: "https://help.pricelabs.co/portal/en/kb/articles/newbook"
category: "dynamic-pricing/integration/n-s"
updated: "2026-10-15"
created: "2020-05-15"
tags: "pms integration, new book, newbook"
---

# How to Integrate PriceLabs with NewBook

PriceLabs can send **daily rates, minimum stay requirements**, and **extra person fees** to NewBook for up to **540 days** in advance.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## Step 1: Prepare Your NewBook Account

1. Contact Newbook Support at [support@newbook.cloud](mailto:support@newbook.cloud) to request a connection to PriceLabs. The team will send you your **Newbook API key**.

2. Once you have your API Key, log in to your Newbook account.

3. **Activate PriceLabs** in Newbook
  1. Navigate to **Menu → **Administration →**Newbook Administration → 3rd Party Booking Channels
**![image](https://help.pricelabs.co/galleryDocuments/edbsn075075eb78b90adc1755ac986738141a252d8adee19cd5e55737b7d36cb3d7fe6534ec52a48f7a85734df0afd85bc8fa?inline=true)

  2. Locate and click on **PriceLabs
**
  3. Fill out the **Incoming Booking Details** section
![image](https://help.pricelabs.co/galleryDocuments/edbsne580407376d80394f1be0c9cb8b69b3c281fd15f892a27a933eff4d9214297a0cdd5be2fd6828bf94dac93e485d9d730?inline=true)

4. **Map Categories & Rate Types**

  1. Under the PriceLabs Mapping section, enter a number in the RateCode boxes for each Category Code and Rate Code.
    1. **Category Codes** must match the **Category ID** in **NewBook**.

      1. To locate the Category ID:

        1. Open Menu Search

        2. Select Categories

        3. Locate 'Options' from the top right-hand side and hover over

        4. Select Column Configuration
![image](https://help.pricelabs.co/galleryDocuments/edbsnd768436eaf339bd3c997549e4f9ca9c3472b43d100869e4133501979a22066727649d4ce3364efaddacefc97d54ab777?inline=true)
        5. Select who you are configuring for - You (your own User only) / The Crown Hotel (all Users)

        6. From the right-hand side locate and select to add ID# to the left-hand side by selecting the green plus button
![image](https://help.pricelabs.co/galleryDocuments/edbsn1ac73789a1e9db0727523433ba57aad3b53d978c9c868c043576ffb11dc18f6b2060aeb6d19716fac74b0aa24f3d6925?inline=true)
        7. Save Configuration
![image](https://help.pricelabs.co/galleryDocuments/edbsne6de78d0439abd61c279177c32140a7cbef3f8894c5e8fd61e97d19d5c231b80808b15d050597fa0472ce1d67e4650d3?inline=true)
        8. Once you have the Category ID's visible, please head back to the 3rd Party Booking Channels page to add the Category ID's in the RoomCode field

    2. **Rate Codes** should be mapped with the word **‘pricelabs’**. Only map your **Master Rate**.

    3. Make sure your **RoomCode** contains only **letters and numbers **without any **spaces or special characters**.
![image](https://help.pricelabs.co/galleryDocuments/edbsne580407376d80394f1be0c9cb8b69b3c30e0c531748706736613036705ef08bdfe87e0d072ef2c3de8679416b5d037f6?inline=true)

  2. Leave **Category Codes blank** for any listings you do not wish to map.

  3. Click **Save**

## Step 2: Connecting NewBook to PriceLabs

1. Log into PriceLabs.
2. Click "**Add your listings**" (if you have no listings) or "**Add/Reconnect Listings**" (if you already have listings).
3. Select "**PMS / Channel Manager**" and choose "**NewBook**" from the dropdown.

4. Enter your **Newbook API Key** and click **Connect**
![image](https://help.pricelabs.co/galleryDocuments/edbsn010453f0b506a771ac8805249997c046812c09ea1414e157ac543225740103b11cf02b1c41a39acf1f8093679e026b23?inline=true)

5. Once connected, your NewBook listings will appear in your PriceLabs dashboard

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your NewBook account to verify updates

  1. Your PriceLabs **rates **will appear in bold text on the **Rates Chart**

  2. To view the **minimum stay requirements**, hover over any date
![image](https://help.pricelabs.co/galleryDocuments/edbsn97a20084b2a501fae19439251ebb97d48c249a7a691faf4af228fdfbb12809a818906286ca7f78934f71385f52b1d54d?inline=true)

## Troubleshooting Common Issues

### NewBook Location Errors

Set up the location coordinates for your property in NewBook:

1. From your Menu Search type Sites.

2. Locate and Select the required Site 
![image](https://help.pricelabs.co/galleryDocuments/edbsn2a5d41d02af656610c203dfd4d462f8d13426f63cc6c374f76107a7b3003fca9159a42ebc879f9d9dfc882a5e4d35ce3?inline=true)
3. From the Top Navigation Bar select Edit Apartment/Site 
![image](https://help.pricelabs.co/galleryDocuments/edbsn1b4a64b077d289dafedd39f5fecfa6701e9e9262ee011ec2baeca3e2b8624f409205bcec68bacf92e74cb224cb58d0ff?inline=true)

4. Select the Address Information Tab
5. In the Address Lookup Bar type the Site Address and select from the Dropdown Box
![image](https://help.pricelabs.co/galleryDocuments/edbsna8769126b5ab216a4ac5a15ae3c9980a9544131ecf790476606cb57854bc7adee4ecef745f80f1c739bd6dadf60ba420?inline=true)

6. From the Top Navigation Bar select Save 

You can also update the location of your listings in PriceLabs from the Manage listings page by doing the steps on [this](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs) guide.
## Next Steps
✅ Review pricing and rules regularly.
✅ Join our [Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/) for further insights.
✅ With these steps, your PriceLabs-NewBook integration should run smoothly!
