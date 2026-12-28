---
title: "How to Integrate PriceLabs with Previo"
permalink: "how-to-integrate-pricelabs-with-previo"
article_id: "388498000255637005"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-previo"
category: "dynamic-pricing/integration/n-s"
updated: "2025-12-19"
created: "2024-09-16"
tags: "integration, previo, dynamic pricing"
---

# How to Integrate PriceLabs with Previo

PriceLabs can send dynamic prices and minimum stay restrictions to your listings for dates up to 365 days from today.

## Feature Availability

See what features work with your PMS. [Click here](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Before You Start
**

1. If your listings are hotel listings, contact Previo to request activation of the PriceLabs connection.

2. Previo only allows us to update a min-stay of up to 28 days. If you set a minimum stay greater than this, sync will fail.

## Step 1: Ensure that you have Initial Prices and Availability in Previo

1. Log into your Previo account.

2. Ensure that all the room types have initial prices and availability set for at least 2 years in future.

  1. To check this, click on 'Pricelist' menu as shown below.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXeCTqIoQ7ngjouDjfi7Rtb4mZJohp7CyYyySdREEk24JvaFDmYKEsTNmC8OySXzwqywXXb6FkBfqtDb9QZWZVP4qC6yTqRTuzvrsVDFBMpz_e5jkcy9eWl6NVSQn_K5l35nQWZ1EA?key=3qHJ95N8DhCE4l6tg2FncKD_)
  2. Here, you will be able to review the prices and availability set for your room types and verify all the room types have initial prices and availability set for at least 2 years in future. 

⚠️ Note: If a room type shows availability but lacks rates, PriceLabs will automatically update the rates for those dates once syncing is enabled.
## Step 2: Ensure the rates are configured based on the number of occupants rather than on the entire room in Previo
This is because PriceLabs support syncing rates based on the "Pricing Policy" where rates vary depending on the number of people in the room. To check this, please follow the steps below:

1. Go to Pricelist from the top navigation bar.
2. Select Pricelist from the dropdown.
3. Click on the Settings icon at the top-right corner.
4. Locate the Pricing Policy section in General.
5. Select "**Rate differs depending on the no.of people in the room.**"
6. Click Save to confirm the changes.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXe03h6Qwhf8j1M5aWC23K1NAhDZ_emmMqu4vrmBBI-Jt0QBQD7pRK1eKYFfDfHq_FCDIsaz9jDiNyuA8roI3TOP8MNFQnWxs4Bi_Z0S70-B7GRcoQL5Riv0RXLg688Ci-YswsbizA?key=3qHJ95N8DhCE4l6tg2FncKD_)

## Step 3: Ensure the rooms are configured to be set as “offered online”

1. Go to Settings from the top navigation bar.
2. Select Hotel → Rooms.
3. You will see a list of all accommodations, each with an "Offer Online" option.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfS_YvRKhkBuUvJrE-OWFSfG9TEXk4Dj9QE428B03FRrPe6FFX-a-mDJtbVlQi-bUqJqkuu_SyrtoZPM2j27ztHHgB8CNm3F3sZ02xLECK0k30joflcJx8vnb0_xnv9YxIUqe0R?key=3qHJ95N8DhCE4l6tg2FncKD_)
4. For each listing:
  1. Click the Edit icon.
  2. Check the "Offer Online" box.
  3. Click Save to confirm the changes.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcPYZAyW30OO9eNArrcZe199Em_sVewjm0c7SqxHiRHVt5UOKFUok1PTHC3GXBS882ZIontnU131j7rRVdgNe5Le11gdkn37xmURxPj_Bs1xHmCfPJxrP5seFN6QN164TTqgAU0Ng?key=3qHJ95N8DhCE4l6tg2FncKD_)

##

## Step 4: Ensure the minimum stay restrictions are configured based on the number of days and room types in Previo

##
1. Go to Pricelist from the top navigation bar.
2. Click on Settings at the top right end as shown:
![image](https://help.pricelabs.co/galleryDocuments/edbsnb07b9c26972cb39a714e490ca9392c933b0d591bdb4d0af7c075346f11f1d8cee59fbae40b43aae745c5ae11e86d7604?inline=true)3. Click on Restrictions tab. Select the method of setting the minimum and maximum of length of stay as "by days and room types" and Click on Save
![image](https://help.pricelabs.co/galleryDocuments/edbsn1c836318f1ab45c16774f6746d9b3bf31269a5183cd2cbce3c04bf5769ac02df37e41f057fd8c42abe525a520e777d1b?inline=true)

## Step 5: Note the Hotel ID

Note the Hotel ID which is present in the URL for your hotel in Previo, as indicated in the below screenshot.![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdBJxIrjKwhFp-zMEQ_4xzrCfaReL2Fu7udkz4-Ik3mT3xyhqDJ8sMbgMNuWCAjKfzi30r_u9YqwZNnktbG_pqZUUYGasVVzdH0MricEP418EndpXoKG9g7YnmuQyUOMlL6lqzroA?key=3qHJ95N8DhCE4l6tg2FncKD_)
## Step 6: Import Listings into PriceLabs

1. Log into your PriceLabs account.

2. Click Add your listings or Add/Reconnect listings.

3. Select Previo from the dropdown menu.

4. Enter your Previo Hotel ID.

5. Click Connect.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfWLXtdZ7A0Q2HRcNTBhci8OOSutEHztxq2QJfZ5jRAgQMj_gsOxk8oqNobX8-iPxHy_tizKAO782y2zVs4NHW8kdg4H-EdF40nMWiElpxzF3aZswUFNl5TA7nT2NecVbVhJTcTTg?key=3qHJ95N8DhCE4l6tg2FncKD_)
Your Previo listings should now appear on your PriceLabs dashboard!

## Step 7: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.

2. Review your pricing and settings in PriceLabs.

3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.

4. Check your Previo account to verify updates

## Additional Information

### How to update prices for different occupancies in Previo?

By default, we will update the same prices for all occupancies for a room type in Previo. However, if you wish to set different prices for different occupancies, you can do so by setting extra person fees like below. To learn more about extra person fees, click here.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXc5o2B4UkNyoSKmUszzoiN5G-V0yIIVknY6gy1HaIJT_cPLnHRXdGZFHXmw8xbtHirusTH7azr6BBpuwM4DXnPq_M_JtwgVK9J9ERnGgrHABaafKSlj69FUcQRr8KE4JAMo8bnW6w?key=3qHJ95N8DhCE4l6tg2FncKD_)
### Updating Minimum Stay in Previo

Previo does not allow us to update a min-stay greater than 28 days. If the min-stay on any date in the calendar is set greater than 28, the sync will fail.

## Troubleshooting Common Issues

### Issue: No Rates Available for Occupancy 1 in Previo
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdr_9eQHDeMy6iz_c1iFoQYO1ojK11IG5LJn5KzyX9Y4EXmplxHRiNkweSKL3zFJO5bMB6b-5TycovbAkWaLM7q7MP8BuP47JFgvHJaPbJRJ0avXfKdogSQFAREXs21UIRrcg1S?key=3qHJ95N8DhCE4l6tg2FncKD_)**Cause**: This error happens when rates are configured based on the entire room rather than the number of occupants in Previo because PriceLabs support syncing rates based on the "Pricing Policy" where rates vary depending on the number of people in the room.**Solution**:
Go to Pricelist from the top navigation bar.

1. Select Pricelist from the dropdown.

2. Click the Settings icon at the top-right corner.

3. Locate the Pricing Policy section under General.

4. Select **Rate differs depending on the number of people in the room**.

5. Click Save to apply the changes.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXe03h6Qwhf8j1M5aWC23K1NAhDZ_emmMqu4vrmBBI-Jt0QBQD7pRK1eKYFfDfHq_FCDIsaz9jDiNyuA8roI3TOP8MNFQnWxs4Bi_Z0S70-B7GRcoQL5Riv0RXLg688Ci-YswsbizA?key=3qHJ95N8DhCE4l6tg2FncKD_)

### Issue: Listing Not Configured as “Offered Online”

**Cause**: This error happens when the listing is not configured to be set as offered online due to which we are unable to fetch rates for your listing from Previo.
**Solution**:

1. Go to Settings from the top navigation bar.

2. Select Hotel → Rooms.

3. You will see a list of all accommodations, each with an "Offer Online" option.![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfS_YvRKhkBuUvJrE-OWFSfG9TEXk4Dj9QE428B03FRrPe6FFX-a-mDJtbVlQi-bUqJqkuu_SyrtoZPM2j27ztHHgB8CNm3F3sZ02xLECK0k30joflcJx8vnb0_xnv9YxIUqe0R?key=3qHJ95N8DhCE4l6tg2FncKD_)
4. For each listing:

  1. Click the Edit icon.

  2. Check the Offer Online box.

  3. Click Save to confirm the changes.
![image](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcPYZAyW30OO9eNArrcZe199Em_sVewjm0c7SqxHiRHVt5UOKFUok1PTHC3GXBS882ZIontnU131j7rRVdgNe5Le11gdkn37xmURxPj_Bs1xHmCfPJxrP5seFN6QN164TTqgAU0Ng?key=3qHJ95N8DhCE4l6tg2FncKD_)

## Next Steps
✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Previo integration should run smoothly!
