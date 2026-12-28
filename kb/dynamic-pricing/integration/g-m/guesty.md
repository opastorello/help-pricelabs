---
title: "How to Integrate PriceLabs with Guesty"
permalink: "guesty"
article_id: "388498000006733083"
source: "https://help.pricelabs.co/portal/en/kb/articles/guesty"
category: "dynamic-pricing/integration/g-m"
updated: "2026-09-20"
created: "2019-07-25"
tags: "pms integration, guesty"
---

# How to Integrate PriceLabs with Guesty

PriceLabs can send **daily rates, minimum stay requirements, check-in/out restrictions, weekly and monthly discounts, **and **extra person fees **to both single and multi-unit Guesty listings for up to **540 days**. 

## Feature Availability

See what features work with your PMS. [**Click here**](https://docs.google.com/spreadsheets/d/1axr1eg93uwQAZBmiC8yKsS20-GrayE6_3e1MWJDoR9M/edit?usp=sharing) to check which customizations are supported for your platform, so you know what options will be available once your listings are connected.
## **Before You Start**

- By default, listings within a single Guesty account must be managed under one PriceLabs account. If you need for add some of your listings to a second PriceLabs account, please follow [Adding Selected Listings From the Same Guesty Account to a Second PriceLabs Account](https://help.pricelabs.co/portal/en/kb/articles/guesty#Adding_Selected_Listings_From_the_Same_Guesty_Account_to_a_Second_PriceLabs_Account:~:text=guide%20here.-,Adding%20Selected%20Listings%20From%20the%20Same%20Guesty%20Account%20to%20a%20Second%20PriceLabs%20Account,-If%20you%20want).

- For Guesty, PriceLabs only pushes weekly or monthly discounts when the discount value is greater than 0%. A value of 0% is not pushed to Guesty. If a weekly or monthly discount is already configured in Guesty, setting the discount to 0% in PriceLabs will not remove or override the existing Guesty discount.
- **Guesty Lite users:** Weekly/monthly discounts and extra guest fees **cannot** be pushed due to Guesty API limitations. To use these features, upgrade to the full Guesty solution.

- **Manual pricing adjustments should not be made** directly on your channels (e.g., Airbnb, Booking.com). Instead, use **Date-Specific Overrides** in PriceLabs.

- The **Stay Restrictions** pushed by PriceLabs can be overridden by rate strategy associated with a listing in Guesty. Before syncing the Stay Restrictions, please remove any restrictions in the assigned rate strategy in Guesty.

- **Same day (customize cut-off hours) in Guesty**: when a cut-off is applied on Guesty for the listing, the calendar on the Guesty side is marked as unavailable, and only an advance block is shown on the calendar.

  - If you've selected Same day (customize cut-off hours), you will see an advance notice block for the entire day on your calendar. This visual block only applies to channels that don't support same-day bookings with cut-off hours. This block won't affect same-day availability for supported channels (Airbnb, Booking.com, Expedia, and Guesty's direct booking integrations).

  - For more information, please see: [Using Advance Notice (cut-off hours) to prepare your listing for the next arrival](https://help.guesty.com/hc/en-gb/articles/9358954734237-Using-Advance-Notice-cut-off-hours-to-prepare-your-listing-for-the-next-arrival)

- **Understanding Minimum Stay Restrictions**
  - **Booking.com Difference:** Guesty sends "Minimum Length of Stay," while PriceLabs supports "Minimum Stay from Arrival." This may cause discrepancies on Booking.com but not on Airbnb/VRBO.
    - **Minimum Stay Through:** The highest minimum stay requirement for all dates in a booking must be met.
    - **Min Stay Arrival Restriction:** Only the arrival date’s minimum stay is considered.

    - **Example: **A guest wants to book **Friday to Sunday**:
![image](https://help.pricelabs.co/galleryDocuments/edbsn0fed3ad8af6b79617d2468f274c3bb0e5217ecf5761d5b90ff85a5efe586badfb9e94f0d250d23712995454f93c03ab3?inline=true)
**Guest Booking Possibilities:**
      - **Minimum Stay Through
**
        - ✅ 1 night starting Friday (meets Friday’s 1-night requirement)
        - ✅ 3 nights starting Friday (meets Saturday’s 3-night requirement)
        - ❌ 2 nights starting Friday (does not meet Saturday’s 3-night requirement)

>
>
>
- **Min Stay Arrival Restriction**
  - ✅ 1 night starting Friday
  - ✅ 2 nights starting Friday
  - ✅ 3 nights starting Friday

## **Step 1: Preparing Your Guesty Account**

1. Sign in to your Guesty account.

2. In the top navigation bar, click ![the integration center icon](https://res.cloudinary.com/customer-experience/image/upload/q_auto,f_auto/v1732021547/KB/GFP%20HC/Icons/Integration_center_rmmbyb.png) and select Marketplace.

3. Search for "PriceLabs" then click Connect.

4. At the top right, click Connect.

5. In the pop-up, copy the API key.

6. Click OK.

Please note that the API key is only valid for 4 hours, so proceed to the below steps to connect immediately.
## **Step 2: Connecting Guesty to PriceLabs**

1. **Log in to PriceLabs**, then:
  - Click **"Add Your Listings"** or **"Add/Re-import Listings"**.
  - Select **Guesty** and paste the **Integration Token**.
  - (Optional) Untick the option to import listing nicknames from Guesty.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc4cc1f7d7dd931b2e98ca1be59f44a737ee89abd004de5cb03e65495053282563723229728e5706d249d187f30ff2a57?inline=true)

Your Guesty listings will now appear on the PriceLabs dashboard, ready for customization and syncing.

To verify integration, go to **Guesty → Account → Integrations → My Integrations → PriceLabs**.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf560bf14a623d7dc498de49b4de2efa5ee9f6589b3243415c08e20c5772c25b0b94498dfffc536d2e2dc7fa723c20abe?inline=true)

## Step 3: Reviewing & Syncing Prices

1. Follow the **[Getting Started](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide)** guide to set up your listings.
2. Review your pricing and settings in PriceLabs.
3. Enable **Sync Prices** for automatic updates, or click "**Sync Now**" to push updates immediately.
4. Check your Guesty account to verify updates

## **Adding More Listings or Reconnecting Guesty to PriceLabs**

If you’ve added new listings in Guesty or need to reconnect your account:

**Since API Key from Guesty is only valid for 4 hours, if it is past 4 hours since you last reconnected, reconnect in Guest first.**

1. In your **Guesty **account.
  1. In the side navigation menu, click icon **Integrations **to open the dropdown menu.
  2. Select **Marketplace**.
  3. Click the "**PriceLabs**" thumbnail.
  4. Click **Disconnect **first and then **Connect **again.
  5. In the pop-up, click **Copy **text icon to copy the **API key**.
  6. Click **OK**.

2. Reconnect in **PriceLabs**,

  1. Click "**Add/Re-import Listings**".
  2. Select **Guesty **and paste the **Integration Token**.
  3. (Optional) Untick the option to import listing nicknames from Guesty.

**If It has been less than 4 hours since you obtained the API Key:**
1. In your **PriceLabs **account, click "**Add/Re-import Listings**".

2. Choose PMS / Channel Manager and select **Guesty**.

3. Click "**Reconnect Existing Account**".

4. Select your Guesty account from the dropdown and click "**Reconnect Account**".
![image](https://help.pricelabs.co/galleryDocuments/edbsnae5131c586e5193296ac87d3f38d18bd508488fe46c1b75188c99bc75b44f37b933e373f20994efe79d3399341615d25?inline=true)

✅ Your new listings will be imported to PriceLabs.

## **Support for Multi-Unit Properties**

- Only the **parent unit** will be displayed in PriceLabs after integration.
- **Occupancy data** for all sub-units will be consolidated under the parent unit.

![image](https://help.pricelabs.co/galleryDocuments/edbsna39a8b81acabc0aaf0b72b9cb340fdd0bde26c7b8ea8157c8b2523dc6652cd3d56b4704ac3d5d0c4684c03698c19b44f?inline=true)

For more details on multi-unit pricing, refer to [our guide here](#).

## Adding Selected Listings From the Same Guesty Account to a Second PriceLabs Account
If you want your Guesty listings to be added to a different PriceLabs account, you can follow the steps below:

1. Generate a token from Guesty and enter it into their first PriceLabs account as stated in [Step 1 and 2](https://help.pricelabs.co/portal/en/kb/articles/guesty#Before_You_Start:~:text=nights%20starting%20Friday-,Step%201%3A%20Preparing%20Your%20Guesty%20Account,-Sign%20in%20to).

2. Remove the listings they wish to manage from the second PriceLabs account. To remove the listings, follow [How to delete listings from PriceLabs?](https://help.pricelabs.co/portal/en/kb/articles/remove-listing)
3. Go back to the Guesty Marketplace, generate a new token (please note: Guesty will show a message that creating a new token will invalidate or disconnect the existing one), and enter this new token into their second PriceLabs account.

  1. You can follow [Step 1 and 2](https://help.pricelabs.co/portal/en/kb/articles/guesty#Before_You_Start:~:text=nights%20starting%20Friday-,Step%201%3A%20Preparing%20Your%20Guesty%20Account,-Sign%20in%20to) again but using the second PriceLabs account.

4. The moment you enter the new token, we update that token across all associated PriceLabs accounts. So, if you have more than two PriceLabs accounts, the most recent token will be reflected in each of them.

## Troubleshooting Common Issues

### Issue: Negative occupancy in PriceLabs calendar

**![image](https://help.pricelabs.co/galleryDocuments/edbsn5e4f8c812fff64e8f9a7501256e0bad4257e0d6e4e2f9d7c2f6ec90060bacaddbb89e796016c3ea80cac243fca0e1b4e?inline=true)
****Cause**: This typically happens when the system detects that more reservations have been made than the available units in that listing. In other words, a negative allotment means that a booking may have exceeded the number of available units, possibly due to manual adjustments, cancellations, or syncing delays with connected platforms.
**Solution**: 

1. Check recent reservations and cancellations to see if any adjustments were made.

2. Review the sync status between Guesty and your connected platforms (Airbnb, VRBO, etc.)

3. Manually update availability to reflect the correct number of open units

### Issue: Minimum Stay in PriceLabs does not reflect in Gue
sty

**Cause**: If you have rate strategy associated with a listing in Guesty, this is what Guesty applies instead of what PriceLabs sends.**Solution**: 

1. Check the listing in Guesty if there are any rate strategy associated with a listing in Guesty

2. Remove the restrictions from the assigned rate strategy in Guesty, allowing PriceLabs to manage them via API.

3. Head back to PriceLabs and click Sync Now on the listing.

### Booking.com Monthly View When Connected Through Guesty
When a Booking.com listing is connected to any API partner—including RMS or PMS platforms—the **monthly calendar view in Booking.com becomes unavailable**. Users will only be able to access the **list view** and **yearly view** of the calendar. This is **expected behavior on Booking.com’s side** and applies universally to listings integrated via API. **[More details here](https://partner.booking.com/en-us/help/reservations/restrictions/setting-length-stay-and-advance-reservation-restrictions?check_logged_in=1#:~:text=Monthly%20view%20calendar%20is%20only,connectivity%20providers%20in%20this%20article.)**.

![image](https://help.pricelabs.co/galleryDocuments/edbsn6c7dd3a935556ed3f211e5f6e852b119237427fcfb9a8782366802fc056cb6e4655001784209603c103f42d4921a6b60?inline=true)
## Next Steps

✅ Review pricing and rules regularly.
✅ Join our **[Intro to PriceLabs Live Training](https://hello.pricelabs.co/training/)** for further insights.
✅ With these steps, your PriceLabs-Guesty integration should run smoothly!
