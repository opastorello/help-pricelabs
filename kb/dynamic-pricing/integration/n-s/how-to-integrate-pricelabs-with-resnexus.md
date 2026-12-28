---
title: "How to Integrate PriceLabs with ResNexus"
permalink: "how-to-integrate-pricelabs-with-resnexus"
article_id: "388498000283689526"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-resnexus"
category: "dynamic-pricing/integration/n-s"
updated: "2026-02-26"
created: "2024-12-30"
tags: "pms integration, resnexus, res nexus, integrations"
---

# How to Integrate PriceLabs with ResNexus

PriceLabs can send **dynamic rates and extra guest fees** to **ResNexus** listings for up to **729 days** in advance.

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.

## **Before You Start
**

- You must set up **Groups** in ResNexus before connecting to PriceLabs.

- Ensure that **units with different rates are not grouped together** to avoid incorrect pricing updates.

- **Bedroom count is not fetched from ResNexus** and must be manually set in PriceLabs.

- **Packaged and complimentary reservations are not shared by ResNexus** via API so they won’t appear in Portfolio Analytics or the Report Builder. See **Additional Options** for details.

## **Step 1: Connect and Setup in ResNexus**

1. Log in to your **ResNexus** account.

2. Go to **Settings > Integrations Marketplace**.

3. Click **Learn More** under PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsne70403a9354e26eff12df49b0c3e040f965fcd6f3d623a2629e0926ee2a2eb6d4074f96c44815fa9e3977651a72ffd8d?inline=true)
4. Click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd678f7029cb154a90069c36eb507e67ffa7853cb076934733deea6bf4ab325a296f90c5974748d1b751e48d0d760c4e1?inline=true)
5. On the registration page, click **Register**.

You will be redirected to the **Groups** page automatically.

## **Step 2: Create Groups for Your Units**

1. You should have been automatically redirected to **Groups**. If you are not already on the **Groups** page, select **Groups** from the right-hand side of the page.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf9c86d169e60a3103d92724ebe8ddcfa5bf9f48a65b580264d09d17791d542ce1bee1c26e2eb9423c6f9f57b276c9930?inline=true)
2. Click **Create Group** to open the Group creation window.

3. Enter the **Group Name**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn7e354575689d26e378ca45e95658fea1401e38062feb9dcdbc2e2d4d352c2a7d065e09dc46999bc5aaee032cf41a419a?inline=true)
4. Check the box next to each **Unit/Room** that will be included in the group.

  1. If adding more than one unit, select a **Master Unit** from the drop-down.

  2. The **Master Unit** controls pricing updates for all units in the group.

5. Click **Save**.
![image](https://help.pricelabs.co/galleryDocuments/edbsn2122a73d16d9d3b1dc536a745b9e489398a5c2a8cc771c3b421ecf17f9e9767eb2b5aca5d2f17a41e1595845860044e3?inline=true)

📌 **Note:**

- Only group units **if they have the same allowed number of guests and rates**.

- **Do not group units** with different rates, as PriceLabs will apply the same rate adjustments to all grouped units.

- Ensure that **group configurations match** what is set up in PriceLabs.

## **Step 3: Locate Your Hotel ID in ResNexus**

1. Go to **Settings > Direct Connect**.

2. Scroll to the **PriceLabs section** and select **Settings**.

3. On the **Registration** tab, note your **Hotel ID** (this is unique to your property).
![image](https://help.pricelabs.co/galleryDocuments/edbsn2e458223dccf9de7edf00c57302186d79ca898e401bd3eae52216c61915eb8b7de1f3c970d6c3f56f15cc71e227f7b60?inline=true)

## **Step 4: Connect ResNexus to PriceLabs**

1. Log in to **PriceLabs**.

2. Click **"Add your listings"** on the dashboard.

3. Select **ResNexus** from the drop-down menu.

4. Enter your **Hotel ID** and click **Connect**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnff1f3585fc471bf128896b6daa589f4bef1d0e6a93be1d1d3f91cbd65ff7e38ad6dad9ea7cd0f342828a66a95811ad36?inline=true)
Your listings should now be added to your Pricing Dashboard.
## **Step 5: Set Bedroom Count in PriceLabs**

Since ResNexus does **not** send bedroom counts to PriceLabs, you must set it manually:

1. Go to **Dynamic Pricing > Manage Listings**.

2. Click the **pencil icon** under the **BR Count** column.

3. Select the correct **number of bedrooms** and click **Save**.
![selectedImg](https://help.pricelabs.co/galleryDocuments/edbsne25becb157e14968a6911cc7b417497226b2ea973bd5c7243b3565d3d1aaff4565b3b9ee4a05462a85c022f631c0a147?inline=true)

## Step 6: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your ResNexus account to verify updates

## **Additional Options
**

### **Extra Person Fee**

Extra Guest Pricing for Adults OR Additional Guest Types like children or pets can be set in either PriceLabs or ResNexus. If you prefer to set in up in PriceLabs, you can follow the steps below. Otherwise, they can be set up directly in ResNexus.
**Extra Adult Guest Pricing**
You can configure extra adult fees through the Extra Person Fee module within customizations.
![image](https://help.pricelabs.co/api/v1/threads/388498000347485166/inlineImages/edbsn8d6cfa94c5a79aa121e197adf5c54fb17b2db37d14b765a3846f0b5726656ec1680ef62517c144660c78ba72c40b85d92ec97b4a33944aa3c8e2868e0b6ca4e0f33da67f4226e1043cf21578236d1afd?et=197f78c47c6&ha=76b6889c5843ec3201a5feefc16005aed2c721bb9a816f878eefc72edc635b0f&f=1.png)

Refer to this help article for step-by-step guidance: [**Extra Person Fee**](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee)
**Extra Guest Pricing for Additional Guest Types like children, pets, etc**.

1. Go to Manage Listings → Extra Guest Mapping                         
 ![image](https://help.pricelabs.co/api/v1/threads/388498000347485166/inlineImages/edbsn8d6cfa94c5a79aa121e197adf5c54fb17b2db37d14b765a3846f0b5726656ec1680ef62517c144660c78ba72c40b85d9fc9c99c366ee24657ade6876f28397b393a6b069d9919e82beb0cbf0a72579fe?et=197f78c47c7&ha=85b0ca83109ee3c4c26b0e819e2ad44fba9f7b912e64f3c9e2a93b2f385f1ff1&f=2.png)   
2. For each hotel, click on the dropdown under Extra Guest Type                         
  ![image](https://help.pricelabs.co/api/v1/threads/388498000347485166/inlineImages/edbsn8d6cfa94c5a79aa121e197adf5c54fb17b2db37d14b765a3846f0b5726656ec1680ef62517c144660c78ba72c40b85d9a93595a8c53d8bb735d57e4d514bbeaa3ccf38f690863798cf35ffbfdf261fd4?et=197f78c47c7&ha=e92158453b84e7f7987d7edc44d794e99db74b40112dc2ee977ac8f3cabdcd20&f=3.png)
3. To set different extra guest fees for different room types or listings, choose the specific listing from the listing dropdown as shown below.
![image](https://help.pricelabs.co/galleryDocuments/edbsna454d9fc451e25a6e12cffed174578541368b5638b56164f74bb7d335a6ace7369381d6f24b4403164674fd0d2ecb768?inline=true)

4. Map the guest types supported in ResNexus (e.g., Children, Pets) and configure the extra charges accordingly
![image](https://help.pricelabs.co/api/v1/threads/388498000347485166/inlineImages/edbsn8d6cfa94c5a79aa121e197adf5c54fb17b2db37d14b765a3846f0b5726656ec1680ef62517c144660c78ba72c40b85d94f728945f70f292df41388b2c0a8be0f76b17e719b7d9a21acdd9f0ba1624d6b?et=197f78c47c7&ha=edbab4d19d734959b568e8396cf028ffc7469794e91507fd44fa9e5bb176c114&f=4.png)
5. Please make sure the guest types in PriceLabs match those in ResNexus. For instance, if Guest 3 in ResNexus is “Pet,” then set Guest 3 as “Pet” in PriceLabs as well.
![image](https://help.pricelabs.co/api/v1/threads/388498000347485166/inlineImages/edbsn8d6cfa94c5a79aa121e197adf5c54fb17b2db37d14b765a3846f0b5726656ec1680ef62517c144660c78ba72c40b85d9cd955108a71af96df4919ccfc6b5c3ba944dca6f2b601678d59b75f06323c6df?et=197f78c47c7&ha=4b5b7477ad2cd1f75b779c62d333c7a8109f10e2aa43fd97f36f299590a84962&f=5.png)
6. Click Save once your configuration is complete.

Once configured, these prices will be pushed to all room types in that hotel from the next sync onward. You may also trigger a manual sync to push them immediately and verify within ResNexus.

**Important Notes**:
1. Setting pets in PriceLabs will make the fee reflect as part of the nightly rate and not a separate fee.  If you prefer to have a one time pet fee shown on the breakdown instead, you can put it in the listing's retail section and have the guest add it manually at checkout.
2. If this option is not available, please re-import your listings from ResNexus. This step is required to enable extra guest setup for each hotel.

## **Upload Packaged and Complimentary Reservations**

When using PriceLabs with ResNexus, it's important to be aware of certain limitations related to reservation data shared through their API:

-

**Packaged Reservations Not Included**

ResNexus does **not** share *Packaged reservations* through their API. As a result, these types of bookings will **not appear** in Portfolio Analytics or the Report Builder in PriceLabs.

-

**Complimentary Reservations Excluded from API**

Reservations marked as **complimentary**—typically bookings made through promotions where the cost is zero—are also **not included** in the data received via the API. Despite not appearing in reports, these bookings **do count toward occupancy calculations** in ResNexus.

If you want to include these reservations in your reporting, we recommend using the **manual CSV upload feature** in PriceLabs to add them to your data set. Here's how to: **[Upload Reservations Using CSV in Portfolio Analytics
](https://help.pricelabs.co/portal/en/kb/articles/upload-reservations-using-csv-in-portfolio-analytics)**

## Troubleshooting Common Issues

### Issue: PriceLabs has sent the rates but it is not reflecting accurately in ResNexus
**Cause**: Rules can be set in ResNexus  to modify rates pushed by PriceLabs via the Yield management settings.**Solution**: If discrepancies in the rates/bookings are observed, check the yield management rules within ResNexus to ensure PriceLabs rates are applied accurately.

1.  Navigate to the settings page and select Yield Management.
![image](https://help.pricelabs.co/galleryDocuments/edbsnd644ee2c8b6591392a6039a0c1e2e427ccf38721bb754131c60fee8e92522e9187341b46fcae81fd75aed9781729093b?inline=true)

2. On the Yield Management page, you have a few options for disabling Yield Management rules. Check and verify them accordingly.
![image](https://help.pricelabs.co/galleryDocuments/edbsnca11a8a9a89aac9602365c436cab9766cdbfe2bb51ffcc29641a8d7f74817ebdbf968f78220c7103256b6e3a057c1d65?inline=true)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-ResNexus  integration should run smoothly!
