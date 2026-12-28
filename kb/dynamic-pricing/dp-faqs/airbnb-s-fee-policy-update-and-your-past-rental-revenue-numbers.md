---
title: "Airbnb's Fee Policy Update and Your Past Rental Revenue Numbers"
permalink: "airbnb-s-fee-policy-update-and-your-past-rental-revenue-numbers"
article_id: "388498000579656161"
source: "https://help.pricelabs.co/portal/en/kb/articles/airbnb-s-fee-policy-update-and-your-past-rental-revenue-numbers"
category: "dynamic-pricing/dp-faqs"
updated: "2026-11-09"
created: "2026-09-09"
---

# Airbnb's Fee Policy Update and Your Past Rental Revenue Numbers

## Overview

If you're on Airbnb and use PriceLabs to track Rental Revenue, you may notice numbers for bookings made before September 15, 2026 look slightly higher than before. This is a direct result of Airbnb's move to a host only fee model, and this article explains why. It only affects reporting for past split fee bookings. It does not affect your upcoming bookings or the amount Airbnb actually paid you.

## Why this is happening

Airbnb is migrating all hosts to a host only fee model (15.5% commission) by September 15, 2026. Hosts on the previous split fee model generally raised their nightly rates by about 15% after switching, to maintain the same payout. Without an adjustment, this would show up in PriceLabs as an artificial jump in revenue, one that has nothing to do with any pricing decision you made.

To keep historical numbers comparable to current ones, we've updated the Rental Revenue formula for bookings made under the split fee model.

## What changed

****

|  | Formula |
|---|---|
| Previous | Adjusted Rental Income + Extra Person Fees |
| Updated | Adjusted Rental Income + Extra Person Fees + Guest Service Fee |

The Guest Service Fee is the fee Airbnb charged the guest directly under the split fee model. It was never part of your payout. Adding it back into the reported Rental Revenue puts split fee bookings on the same basis as host only fee bookings, so your historical and current numbers line up.

### Example

****

>

>

>

>

>

|  | Split fee booking |
|---|---|
| Accommodation charge (Adjust Rental Income) | $100 |
| Host service fee | $3 |
| Guest service fee | $15 |
| Actual payout to host | $97 |
| Reported Rental Revenue (updated formula) | ~$115 (Adj. Rental Income + Guest Service Fee) |

The $115 figure matches what an equivalent host only fee booking would report. This is a reporting adjustment only. It does not change what you were actually paid.

## Does this affect my upcoming bookings?

No. This only applies to bookings made before September 15, 2026 while you were on the split fee model. Once you're on Airbnb's host only fee model, there is no separate Guest Service Fee on your reservations, so it's null for those bookings and the formula automatically reduces to Adjusted Rental Income + Extra Person Fees, exactly as it works today. This is a one time normalization tied to the fee model transition, not an ongoing change to how revenue is calculated going forward.

## What if I've already customized my revenue formula?

If you've set a custom Rental Revenue formula in Account Settings, this update does not apply to you and your existing setup is unchanged. If you'd like the same normalization applied to your custom formula, you're welcome to update it anytime, the choice is yours.
## Can I change how my revenue is calculated?

Yes. You can view or adjust your Rental Revenue formula anytime in your [Revenue Formula Builder](https://app.pricelabs.co/account_settings?tab=revenue_formula) under Account Settings.

## Still have questions?

Reach out to [support@pricelabs.co](mailto:support@pricelabs.co) and we're happy to walk through your specific numbers.
