# PriceLabs Knowledge Base Docs

> Markdown mirror of the [PriceLabs Knowledge Base](https://help.pricelabs.co/portal/en/kb/pricelabs) — auto-updated daily via GitHub Actions.

[![CI](https://github.com/opastorello/help-pricelabs/actions/workflows/update-docs.yml/badge.svg)](https://github.com/opastorello/help-pricelabs/actions/workflows/update-docs.yml) <!-- badge:files -->![490 files](https://img.shields.io/badge/files-490-blue)<!-- /badge --> <!-- badge:date -->![2027-01-01](https://img.shields.io/badge/updated-2027--01--01-green)<!-- /badge -->

**Source:** https://help.pricelabs.co/portal/en/kb/pricelabs · **Language:** English (original) · **Format:** one `.md` file per article, with YAML frontmatter (title, permalink, updated date and source URL).

---

## Structure

| Directory | Files | Description |
|---|---|---|
| `kb/account/` | 15 | Account |
| `kb/dynamic-pricing/` | 395 | Dynamic Pricing |
| `kb/getting-started-with-pricelabs/` | 8 | Getting Started with PriceLabs |
| `kb/listing-optimizer/` | 9 | Listing Optimizer |
| `kb/market-dashboards/` | 27 | Market Research |
| `kb/portfolio-analytics/` | 23 | Portfolio Analytics |
| `kb/pricing-and-billing/` | 13 | Pricing and Billing |
| `catalog.json` | — | Full index (categories + articles), generated on every sync |
| `skill.md` | — | Usage guide for agents/LLMs |

---

> To find an article, use `catalog.json` or `grep -ri` over `kb/`. Each file has a `source:` frontmatter field with the official URL.

## Account

### account/free-tools

| File | Title | Updated | Source |
|---|---|---|---|
| `bookinganalyzer.md` | BookingAnalyzer: Understand Booking Trends in Your Listings | 2025-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/bookinganalyzer) |
| `dark-mode-a-comfortable-way-to-view-pricelabs.md` | Dark Mode: A comfortable way to view PriceLabs | 2026-10-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/dark-mode-a-comfortable-way-to-view-pricelabs) |

### account/logs

| File | Title | Updated | Source |
|---|---|---|---|
| `account-logs-track-settings-changes-made-in-your-account.md` | Account Logs: Track settings changes made in your account | 2025-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/account-logs-track-settings-changes-made-in-your-account) |

### account/settings

| File | Title | Updated | Source |
|---|---|---|---|
| `dashboard-and-usability-settings.md` | Advanced Settings | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/dashboard-and-usability-settings) |
| `profile-settings.md` | Changing or Updating Your Email Address, Password, and Profile settings | 2025-05-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/profile-settings) |
| `giving-your-team-access-to-your-pricelabs-account.md` | Giving your team access to your PriceLabs account | 2026-08-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/giving-your-team-access-to-your-pricelabs-account) |
| `multi-factor-authentication-mfa.md` | Multi-Factor Authentication (MFA)  | 2026-06-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/multi-factor-authentication-mfa) |
| `pricelabs-mcp-ai-connector.md` | PriceLabs MCP (AI connector) | 2026-08-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-mcp-ai-connector) |
| `price-evolution-logs-track-price-changes.md` | Pricing Logs: Track Price Changes in Your Listings | 2025-09-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/price-evolution-logs-track-price-changes) |
| `revenue-formula-builder.md` | Revenue Formula Setting | 2026-08-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/revenue-formula-builder) |
| `timed-sync.md` | Scheduling When Your Listing Syncs (Timed Sync) | 2026-11-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/timed-sync) |
| `understanding-the-settings-page.md` | Understanding the Account Settings Page | 2025-05-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-the-settings-page) |

### account/troubleshooting

| File | Title | Updated | Source |
|---|---|---|---|
| `do-i-need-to-have-a-listing-to-create-an-account.md` | Do I need to have a listing to create an account? | 2025-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/do-i-need-to-have-a-listing-to-create-an-account) |
| `does-pricelabs-have-a-phone-application.md` | Does PriceLabs have a phone application? | 2026-07-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/does-pricelabs-have-a-phone-application) |
| `how-to-download-the-pricelabs-desktop-app.md` | How to download the PriceLabs desktop app? | 2025-11-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-download-the-pricelabs-desktop-app) |

## Dynamic Pricing

### dynamic-pricing/algorithm

| File | Title | Updated | Source |
|---|---|---|---|
| `about-hyper-local-pulse-new-algorithm-and-faq.md` | About Hyper Local Pulse and FAQ | 2026-05-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/about-hyper-local-pulse-new-algorithm-and-faq) |
| `how-does-the-pricelabs-algorithm-respond-to-natural-calamities.md` | How Does the PriceLabs Algorithm Respond to Natural Calamities? | 2025-04-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-does-the-pricelabs-algorithm-respond-to-natural-calamities) |
| `moving-to-hyper-local-pulse.md` | Migrating to Hyper Local Pulse (less than 10 listings) | 2025-04-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/moving-to-hyper-local-pulse) |
| `migrating-to-hyper-local-more-than-10-listings.md` | Migrating to Hyper Local Pulse (more than 10 listings) | 2025-04-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/migrating-to-hyper-local-more-than-10-listings) |

### dynamic-pricing/basic-setup

| File | Title | Updated | Source |
|---|---|---|---|
| `action-center.md` | Action Center | 2026-08-13 | [link](https://help.pricelabs.co/portal/en/kb/articles/action-center) |
| `creating-a-dummy-listing.md` | Creating a Demo Listing | 2026-09-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-a-dummy-listing) |
| `default-discounts-and-premiums.md` | Default Discounts and Premiums | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/default-discounts-and-premiums) |
| `don-t-skip-this-the-ultimate-checklist-to-ensure-your-pricelabs-setup-is-on-point.md` | Don’t Skip This! The Ultimate Checklist to Ensure Your PriceLabs Setup is On Point! | 2026-06-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/don-t-skip-this-the-ultimate-checklist-to-ensure-your-pricelabs-setup-is-on-point) |
| `guide-for-using-both-airbnb-and-vrbo-with-pricelabs.md` | Guide for using both Airbnb and Vrbo with PriceLabs  | 2025-10-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-and-vrbo-with-pricelabs) |
| `guide-for-using-both-airbnb-booking-com-and-vrbo-with-pricelabs.md` | Guide for Using Both Airbnb, Booking.com, and Vrbo with PriceLabs | 2026-02-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-booking-com-and-vrbo-with-pricelabs) |
| `how-often-are-my-rates-sycned-to-my-pms-and-how-does-sync-now-work.md` | How Often Are Rates Synced & How to Sync Listings? | 2026-06-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-often-are-my-rates-sycned-to-my-pms-and-how-does-sync-now-work) |
| `how-to-check-if-a-pms-is-connected-to-your-airbnb-account.md` | How to Check if a PMS is Connected to Your Airbnb Account? | 2025-12-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-check-if-a-pms-is-connected-to-your-airbnb-account) |
| `how-to-check-if-my-listings-are-synced-successfully.md` | How to check if my listings are synced successfully? | 2026-04-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-check-if-my-listings-are-synced-successfully) |
| `new-to-pricelabs-get-set-up-in-10-minutes.md` | New to PriceLabs? Get Set Up in 10 Minutes! | 2026-11-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/new-to-pricelabs-get-set-up-in-10-minutes) |
| `pricelabs-airbnb-integration.md` | PriceLabs - Airbnb integration, common questions, and errors | 2026-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-airbnb-integration) |
| `setting-base-price.md` | Setting your base price | 2026-10-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/setting-base-price) |
| `what-are-minimum-base-and-maximum-prices-how-to-set-them-up.md` | What are minimum, base, and maximum prices- How to set them up? | 2026-11-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-are-minimum-base-and-maximum-prices-how-to-set-them-up) |
| `what-is-the-control-panel.md` | What is the Control Panel? | 2026-06-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-is-the-control-panel) |

### dynamic-pricing/customizations/advanced-customizations

| File | Title | Updated | Source |
|---|---|---|---|
| `adj.md` | Adjacent NIght Factor | 2026-11-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/adj) |
| `booking-recency-factor.md` | Booking Recency Factor | 2025-06-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/booking-recency-factor) |
| `demand-factor-sensitivity.md` | Demand Factor Sensitivity | 2026-08-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/demand-factor-sensitivity) |
| `extra-person-fee.md` | Extra Person Fee | 2026-05-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/extra-person-fee) |
| `far-out-prices.md` | Far Out Prices | 2026-11-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/far-out-prices) |
| `hard-floor-price.md` | Hard Floor Price | 2026-11-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/hard-floor-price) |
| `length-of-stay-pricing.md` | Length of Stay Pricing Adjustments  | 2026-09-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/length-of-stay-pricing) |
| `pricing-offsets-for-mapped-listings.md` | Pricing Offsets | 2026-07-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-offsets-for-mapped-listings) |
| `direct-booking-tools-integration-using-quote-data-to-inform-pricing.md` | Quote Clicks Data and Search Demand Based Pricing | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/direct-booking-tools-integration-using-quote-data-to-inform-pricing) |
| `rounding-and-smoothing.md` | Rounding and Smoothing | 2026-06-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/rounding-and-smoothing) |
| `safety-minimum-price-15-10-2024.md` | Safety Minimum Price | 2026-06-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/safety-minimum-price-15-10-2024) |

### dynamic-pricing/customizations/bulk-customizations

| File | Title | Updated | Source |
|---|---|---|---|
| `creating-and-managing-groups-with-the-group-creation-wizard.md` | Creating and Managing Groups with the Group Creation Wizard | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-and-managing-groups-with-the-group-creation-wizard) |
| `editing-pricing-customizations-for-multiple-accounts-groups-or-listings.md` | Editing Pricing Customizations for Multiple Accounts, Groups, or Listings | 2026-10-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/editing-pricing-customizations-for-multiple-accounts-groups-or-listings) |
| `account-group-customization.md` | Managing Multiple Listings with Account and Group-Level Customization | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/account-group-customization) |
| `portfolio-occupancy-based-adjustments.md` | Portfolio Occupancy Based Adjustments | 2026-07-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-occupancy-based-adjustments) |

### dynamic-pricing/customizations/customizations-overview

| File | Title | Updated | Source |
|---|---|---|---|
| `customizations-which-allow-below-minimum-prices.md` | Customizations which allow Below Minimum Prices | 2026-05-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/customizations-which-allow-below-minimum-prices) |
| `list-of-all-pricelabs-customizations.md` | List of all PriceLabs Customizations | 2025-07-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/list-of-all-pricelabs-customizations) |
| `customizations-smart-presets.md` | Managing Property Types | 2026-11-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/customizations-smart-presets) |
| `preview-prices-graph.md` | Preview Prices Graph | 2026-05-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/preview-prices-graph) |
| `pricing-customizations.md` | Pricing Customizations | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations) |
| `table-view-for-customizations.md` | Table View for Customizations | 2026-06-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/table-view-for-customizations) |
| `customization-hierarchy.md` | Understanding Customization and Date Specific Override Hierarchy | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/customization-hierarchy) |

### dynamic-pricing/customizations/general

| File | Title | Updated | Source |
|---|---|---|---|
| `date-specific-overrides.md` | Date Specific Overrides | 2026-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/date-specific-overrides) |
| `last-minute-prices.md` | Last Minute Prices | 2026-11-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/last-minute-prices) |
| `no-price-updates-for-unavailable-nights.md` | No Price Updates For Unavailable Nights | 2026-09-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/no-price-updates-for-unavailable-nights) |
| `occupancy-based-adjustments.md` | Occupancy Based Adjustments | 2026-07-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/occupancy-based-adjustments) |
| `weekly-monthly-discount.md` | Weekly and Monthly Discounts | 2026-08-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/weekly-monthly-discount) |

### dynamic-pricing/customizations/seasonal-and-minimum-prices

| File | Title | Updated | Source |
|---|---|---|---|
| `advanced-minimum-price-settings.md` | Advanced Minimum Price Settings | 2026-10-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/advanced-minimum-price-settings) |
| `pricing-customizations-profiles.md` | Seasonal Pricing Customizations (aka Pricing Profiles) | 2026-11-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-customizations-profiles) |
| `seasonal-minimum-base-and-max-price-settings.md` | Seasonal Pricing Settings | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/seasonal-minimum-base-and-max-price-settings) |
| `seasonality.md` | Seasonality Factor Sensitivity | 2026-08-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/seasonality) |

### dynamic-pricing/customizations/stay-restrictions

| File | Title | Updated | Source |
|---|---|---|---|
| `checkin-checkout-feature.md` | Check-in & Check-out feature | 2026-08-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/checkin-checkout-feature) |
| `creating-and-using-check-in-check-out-profiles.md` | Creating and Using Check-in Check-out Profiles | 2025-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-and-using-check-in-check-out-profiles) |
| `creating-and-using-min-stay-profiles.md` | Creating and Using Minimum Stay Profiles | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-and-using-min-stay-profiles) |
| `hierarchy-of-minimum-stay-restrictions.md` | Hierarchy of Minimum Stay Restrictions | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/hierarchy-of-minimum-stay-restrictions) |
| `introducing-data-driven-dynamic-minimum-night-recommendations.md` | How the Minimum Stay Recommendation Engine Works | 2026-12-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/introducing-data-driven-dynamic-minimum-night-recommendations) |
| `understanding-min-nights.md` | Setting Dynamic Minimum Stay Restrictions in PriceLabs | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-min-nights) |
| `minimum-stay-on-arrival-vs-minimum-stay-through.md` | Understanding the Difference Between Minimum Stay on Arrival and Minimum Stay Through | 2025-04-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/minimum-stay-on-arrival-vs-minimum-stay-through) |
| `how-to-rectify-min-stay-setting-errors.md` | What happens when Minimum Stay or Check In/Out restriction is removed from PriceLabs? | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-rectify-min-stay-setting-errors) |

### dynamic-pricing/dp-faqs

| File | Title | Updated | Source |
|---|---|---|---|
| `airbnb-fee-structure-change-what-pricelabs-users-need-to-know.md` | Airbnb fee structure change: what PriceLabs users need to know | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/airbnb-fee-structure-change-what-pricelabs-users-need-to-know) |
| `airbnb-s-fee-policy-update-and-your-past-rental-revenue-numbers.md` | Airbnb's Fee Policy Update and Your Past Rental Revenue Numbers | 2026-11-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/airbnb-s-fee-policy-update-and-your-past-rental-revenue-numbers) |
| `availability-management.md` | Can I Block or Unblock My Calendar or Manage Booking Lead Time in PriceLabs? | 2025-09-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/availability-management) |
| `how-to-change-the-currency-of-a-listing.md` | How to Change the Currency of a Listing | 2025-05-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-change-the-currency-of-a-listing) |
| `remove-listing.md` | How to delete listings from PriceLabs? | 2025-11-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/remove-listing) |
| `listing-location-settings-in-pricelabs.md` | How to Edit Listing Location in PriceLabs? | 2026-07-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-location-settings-in-pricelabs) |
| `how-to-edit-the-listing-bedroom-count.md` | How to Edit the Listing Bedroom Count? | 2026-08-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-edit-the-listing-bedroom-count) |
| `how-to-export-rates-as-csv.md` | How to export rates as CSV  | 2025-04-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-export-rates-as-csv) |
| `how-to-hide-listings.md` | How to hide listings from the dashboard? | 2025-11-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-hide-listings) |
| `updating-existing-listings.md` | How to reconnect listings? | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/updating-existing-listings) |
| `impacts-of-not-updating-prices-for-unavailable-dates.md` | Impacts of NOT Updating Prices for Unavailable Dates | 2026-07-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/impacts-of-not-updating-prices-for-unavailable-dates) |
| `inconsistent-rates.md` | Inconsistent Rates | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/inconsistent-rates) |
| `notes.md` | Notes | 2025-12-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/notes) |
| `pricing-beyond-one-year.md` | Pricing Beyond 1.5 Years | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-beyond-one-year) |
| `how-does-pricelabs-manage-fees-from-multiple-channels.md` | Setting Cleaning Fees, Service Fees and Booking Fees | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-does-pricelabs-manage-fees-from-multiple-channels) |
| `upload-download-features.md` | Upload/Download Features in PriceLabs | 2026-09-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/upload-download-features) |
| `using-tags-in-pricelabs.md` | Using Tags in PriceLabs | 2026-03-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/using-tags-in-pricelabs) |
| `vrbo-fee-structure-change-what-pricelabs-users-need-to-know.md` | Vrbo fee structure change: what PriceLabs users need to know | 2026-10-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/vrbo-fee-structure-change-what-pricelabs-users-need-to-know) |

### dynamic-pricing/dynamic-pricing-on-the-mobile-app

| File | Title | Updated | Source |
|---|---|---|---|
| `navigating-your-pricing-calendar-on-the-mobile-app.md` | Navigating Your Pricing Calendar on the Mobile App | 2026-07-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/navigating-your-pricing-calendar-on-the-mobile-app) |
| `navigating-your-pricing-dashboard-on-the-mobile-app.md` | Navigating Your Pricing Dashboard on the Mobile App | 2026-07-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/navigating-your-pricing-dashboard-on-the-mobile-app) |

### dynamic-pricing/integration/0-9

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-integrate-pricelabs-with-3rpms.md` | How to Integrate PriceLabs with 3RPMS | 2026-05-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-3rpms) |

### dynamic-pricing/integration/a-f

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-integrate-anystay-io-with-pricelabs.md` | How to Integrate Anystay.io with PriceLabs | 2026-12-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-anystay-io-with-pricelabs) |
| `how-to-integrate-bnbflow-io-with-pricelabs.md` | How to Integrate BnBFlow.io with PriceLabs | 2026-11-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-bnbflow-io-with-pricelabs) |
| `how-to-integrate-butiksoft-with-pricelabs.md` | How to Integrate Butiksoft with PriceLabs | 2026-11-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-butiksoft-with-pricelabs) |
| `how-to-integrate-fewocation-with-pricelabs.md` | How to integrate FeWocation with PriceLabs | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-fewocation-with-pricelabs) |
| `how-to-integrate-foyera-with-pricelabs.md` | How to Integrate Foyera with PriceLabs | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-foyera-with-pricelabs) |
| `how-to-integrate-pricelabs-with-advancecm.md` | How to Integrate PriceLabs with AdvanceCM | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-advancecm) |
| `how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration.md` | How to Integrate PriceLabs with Airbnb | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airbnb-official-airbnb-integration) |
| `how-to-integrate-pricelabs-with-airhost.md` | How to Integrate PriceLabs with AirHost | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-airhost) |
| `how-to-integrate-pricelabs-with-allolea.md` | How to Integrate PriceLabs with Allolea | 2026-11-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-allolea) |
| `how-to-integrate-pricelabs-with-amenitiz.md` | How to Integrate PriceLabs with Amenitiz | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-amenitiz) |
| `how-to-integrate-pricelabs-with-apaleo-26-11-2024-14-12-2026.md` | How to Integrate PriceLabs with Apaleo | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-apaleo-26-11-2024-14-12-2026) |
| `how-to-integrate-pricelabs-with-aperfectstay.md` | How to Integrate PriceLabs with aPerfectStay | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-aperfectstay) |
| `how-to-integrate-pricelabs-with-argonautas.md` | How to Integrate PriceLabs with Argonautas | 2026-11-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-argonautas) |
| `how-to-integrate-pricelabs-with-artaxnet.md` | How to integrate PriceLabs with Artaxnet | 2026-10-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-artaxnet) |
| `how-to-integrate-pricelabs-with-avahost.md` | How to Integrate PriceLabs with AvaHost | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-avahost) |
| `how-to-integrate-pricelabs-with-avaibook.md` | How to Integrate PriceLabs with Avaibook | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-avaibook) |
| `avantio.md` | How to Integrate PriceLabs with Avantio | 2026-10-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/avantio) |
| `how-to-integrate-pricelabs-with-avirato.md` | How to Integrate PriceLabs with Avirato | 2025-08-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-avirato) |
| `how-to-integrate-pricelabs-with-ayrton-7-2-2024.md` | How to Integrate PriceLabs with Ayrton | 2025-08-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ayrton-7-2-2024) |
| `how-to-integrate-pricelabs-with-barefoot.md` | How to Integrate PriceLabs with Barefoot | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-barefoot) |
| `how-to-integrate-pricelabs-with-base360.md` | How to Integrate PriceLabs with Base360 | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-base360) |
| `how-to-integrate-pricelabs-with-baya.md` | How to Integrate PriceLabs with Baya | 2026-10-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-baya) |
| `how-to-integrate-pricelabs-with-bbplanner.md` | How to Integrate PriceLabs with BBPlanner | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bbplanner) |
| `how-to-integrate-pricelabs-with-bedlink.md` | How to Integrate PriceLabs with BedLink | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bedlink) |
| `how-to-integrate-pricelabs-with-bedloop.md` | How to Integrate PriceLabs with BedLoop | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bedloop) |
| `how-to-integrate-pricelabs-with-beds24.md` | How to Integrate PriceLabs with Beds24 | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-beds24) |
| `better-hotel.md` | How to Integrate PriceLabs with Better Hotel | 2026-01-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/better-hotel) |
| `how-to-integrate-pricelabs-with-biloki.md` | How to Integrate PriceLabs with Biloki | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-biloki) |
| `how-to-integrate-pricelabs-with-bookandlink.md` | How to Integrate PriceLabs with Bookandlink | 2025-11-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bookandlink) |
| `bookerville.md` | How to Integrate PriceLabs with Bookerville | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/bookerville) |
| `bookingautomation.md` | How to Integrate PriceLabs with Booking Automation | 2025-06-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/bookingautomation) |
| `how-to-integrate-pricelabs-with-booking.md` | How to Integrate PriceLabs with Booking.com | 2026-10-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-booking) |
| `how-to-integrate-pricelabs-with-bookingexperts-18-1-2024.md` | How to Integrate PriceLabs with BookingExperts | 2026-04-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bookingexperts-18-1-2024) |
| `how-to-integrate-pricelabs-with-bookingmood.md` | How to Integrate PriceLabs with Bookingmood | 2025-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bookingmood) |
| `how-to-integrate-pricelabs-with-bookipro.md` | How to Integrate PriceLabs with Bookipro | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bookipro) |
| `how-to-integrate-pricelabs-with-boom.md` | How to Integrate PriceLabs with Boom | 2025-11-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-boom) |
| `how-to-integrate-pricelabs-with-bouk.md` | How to Integrate PriceLabs with Bouk | 2025-04-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-bouk) |
| `brightside.md` | How to Integrate PriceLabs with BrightSide | 2026-08-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/brightside) |
| `how-to-integrate-pricelabs-with-buqipi.md` | How to Integrate PriceLabs with Buqipi | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-buqipi) |
| `how-to-integrate-pricelabs-with-castelisrental.md` | How to Integrate PriceLabs with Castelis Rental | 2026-12-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-castelisrental) |
| `how-to-integrate-pricelabs-with-cauceo.md` | How to Integrate PriceLabs with Cauceo | 2026-09-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-cauceo) |
| `how-to-integrate-pricelabs-with-channex.md` | How to Integrate PriceLabs with Channex | 2025-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-channex) |
| `how-to-integrate-pricelabs-with-chevalier.md` | How to integrate PriceLabs with Chevalier | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-chevalier) |
| `how-to-integrate-pricelabs-with-chorus.md` | How to Integrate PriceLabs with Chorus | 2026-08-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-chorus) |
| `how-to-integrate-pricelabs-with-ciaobooking.md` | How to Integrate PriceLabs with Ciaobooking (now Smartpms) | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ciaobooking) |
| `ciirus.md` | How to Integrate PriceLabs with CiiRUS | 2026-08-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/ciirus) |
| `how-to-integrate-pricelabs-with-clickbooking.md` | How to Integrate PriceLabs with ClickBooking | 2025-04-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-clickbooking) |
| `how-to-integrate-pricelabs-with-cloudbeds.md` | How to Integrate PriceLabs with Cloudbeds | 2026-09-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-cloudbeds) |
| `how-to-integrate-pricelabs-with-deskline.md` | How to integrate Pricelabs with Deskline | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-deskline) |
| `direct.md` | How to Integrate PriceLabs with Direct | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/direct) |
| `how-to-integrate-pricelabs-with-domitspms.md` | How to Integrate PriceLabs with Domits | 2026-07-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-domitspms) |
| `how-to-integrate-pricelabs-with-dubizzleholidayhomes.md` | How to Integrate PriceLabs with Dubizzle Holiday Homes | 2026-07-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-dubizzleholidayhomes) |
| `how-to-integrate-pricelabs-with-e4jconnect-vikbooking-25-4-2024.md` | How to Integrate PriceLabs with E4jconnect/VikBooking | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-e4jconnect-vikbooking-25-4-2024) |
| `how-to-integrate-pricelabs-with-easyrentit.md` | How to Integrate PriceLabs with Easy Rent It | 2026-06-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-easyrentit) |
| `how-to-integrate-pricelabs-with-eclipso.md` | How to integrate PriceLabs with Eclipso | 2026-12-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-eclipso) |
| `elina.md` | How to Integrate PriceLabs with Elina | 2026-05-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/elina) |
| `escapia.md` | How to Integrate Pricelabs with Escapia | 2026-03-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/escapia) |
| `estar.md` | How to Integrate PriceLabs with Estar Booking | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/estar) |
| `how-to-integrate-pricelabs-with-everyoffice.md` | How to Integrate PriceLabs with EveryOffice | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-everyoffice) |
| `eviivo.md` | How to integrate PriceLabs with Eviivo | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/eviivo) |
| `how-to-integrate-pricelabs-with-ezcloud.md` | How to Integrate PriceLabs with ezCloud | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ezcloud) |
| `how-to-integrate-pricelabs-with-featherpms.md` | How to Integrate PriceLabs with Feather | 2025-08-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-featherpms) |
| `how-to-integrate-pricelabs-with-felix.md` | How to Integrate PriceLabs with Felix | 2025-08-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-felix) |
| `how-to-integrate-pricelabs-with-fewo-cloud.md` | How to Integrate PriceLabs with fewo.cloud | 2025-10-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-fewo-cloud) |
| `how-to-integrate-pricelabs-with-fewoflow.md` | How to Integrate PriceLabs with fewoFlow | 2026-07-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-fewoflow) |
| `how-to-integrate-pricelabs-with-fidali.md` | How to Integrate PriceLabs with Fidali | 2026-01-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-fidali) |
| `how-to-integrate-pricelabs-with-fnsrooms-20-6-2023.md` | How to Integrate PriceLabs with FNS Rooms | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-fnsrooms-20-6-2023) |
| `how-to-integrate-pricelabs-with-freemium.md` | How to Integrate PriceLabs with Freemium | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-freemium) |
| `how-to-integrate-pricelabs-with-freeonlinebooking.md` | How to Integrate PriceLabs with FreeOnlineBooking | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-freeonlinebooking) |
| `how-to-integrate-pricelabs-with-furnishedhabitat.md` | How to Integrate PriceLabs with Furnished Habitat | 2026-09-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-furnishedhabitat) |

### dynamic-pricing/integration/g-m

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-integrate-pricelabs-with-jadepms.md` |  How to Integrate PriceLabs with Jade PMS | 2026-07-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-jadepms) |
| `how-to-integrate-pricelabs-with-janiis.md` |  How to Integrate PriceLabs with Janiis | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-janiis) |
| `how-to-integrate-pricelabs-with-lobbypms.md` |  How to Integrate PriceLabs with LobbyPMS | 2026-09-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-lobbypms) |
| `how-to-integrate-pricelabs-with-losjitech.md` |  How to Integrate PriceLabs with LosjiTech | 2026-06-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-losjitech) |
| `how-to-integrate-guestai-with-pricelabs.md` | How to Integrate GuestAI with PriceLabs | 2026-11-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-guestai-with-pricelabs) |
| `how-to-integrate-guestlucky-with-pricelabs.md` | How to integrate Guestlucky with PriceLabs | 2026-06-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-guestlucky-with-pricelabs) |
| `how-to-integrate-hans-with-pricelabs.md` | How to Integrate HANS with PriceLabs | 2026-12-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-hans-with-pricelabs) |
| `how-to-integrate-heroes-pms-with-pricelabs.md` | How to Integrate Heroes PMS with PriceLabs | 2026-12-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-heroes-pms-with-pricelabs) |
| `how-to-integrate-homeflow-with-pricelabs.md` | How to Integrate homeFlow with PriceLabs | 2026-10-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-homeflow-with-pricelabs) |
| `how-to-integrate-hoteboost-with-pricelabs.md` | How to Integrate Hoteboost with PriceLabs | 2026-12-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-hoteboost-with-pricelabs) |
| `how-to-integrate-inmoshare-with-pricelabs.md` | How to integrate Inmoshare with PriceLabs | 2026-12-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-inmoshare-with-pricelabs) |
| `how-to-integrate-kimchee-with-pricelabs.md` | How to Integrate Kimchee with PriceLabs | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-kimchee-with-pricelabs) |
| `how-to-integrate-kitospace-with-pricelabs.md` | How to Integrate Kitospace with PriceLabs | 2026-12-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-kitospace-with-pricelabs) |
| `how-to-integrate-new-byte-with-pricelabs.md` | How to Integrate New Byte with PriceLabs | 2026-11-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-new-byte-with-pricelabs) |
| `how-to-integrate-pricelabs-with-galaxy-hotels.md` | How to Integrate PriceLabs with Galaxy Hotels | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-galaxy-hotels) |
| `how-to-integrate-pricelabs-with-gatein.md` | How to integrate PriceLabs with GateIn | 2026-09-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-gatein) |
| `how-to-integrate-pricelabs-with-gesort.md` | How to Integrate PriceLabs with GESORT | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-gesort) |
| `how-to-integrate-pricelabs-with-gracesoft.md` | How to Integrate PriceLabs with GraceSoft | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-gracesoft) |
| `how-to-integrate-pricelabs-with-gried.md` | How to Integrate PriceLabs with Gried | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-gried) |
| `how-to-integrate-pricelabs-with-guesthub.md` | How to Integrate PriceLabs with Guest Hub | 2026-12-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-guesthub) |
| `how-to-integrate-pricelabs-with-guestnova.md` | How to integrate PriceLabs with GuestNova | 2026-09-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-guestnova) |
| `365villas.md` | How to Integrate PriceLabs with GuestWisely (formerly 365Villas) | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/365villas) |
| `guesty.md` | How to Integrate PriceLabs with Guesty | 2026-09-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/guesty) |
| `your-porter.md` | How to Integrate PriceLabs with Guesty for Hosts (formerly YourPorter App) | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/your-porter) |
| `how-to-integrate-pricelabs-with-haven.md` | How to Integrate PriceLabs with Haven | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-haven) |
| `how-to-integrate-pricelabs-with-heytia.md` | How to Integrate PriceLabs with HeyTia | 2026-10-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-heytia) |
| `how-to-integrate-pricelabs-with-homeresa.md` | How to Integrate PriceLabs with Homeresa | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-homeresa) |
| `how-to-integrate-pricelabs-with-homhero.md` | How to Integrate PriceLabs with HomHero | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-homhero) |
| `how-to-integrate-pricelabs-with-hoone.md` | How to Integrate PriceLabs with Hoone | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hoone) |
| `how-to-integrate-pricelabs-with-hos-booking.md` | How to Integrate PriceLabs with HOS Booking | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hos-booking) |
| `how-to-integrate-pricelabs-with-hospiria.md` | How to Integrate PriceLabs with Hospiria | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hospiria) |
| `hospitable.md` | How to Integrate PriceLabs with Hospitable | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/hospitable) |
| `how-to-integrate-pricelabs-with-hosttools.md` | How to Integrate PriceLabs with Host Tools | 2026-05-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hosttools) |
| `hostaway.md` | How to Integrate PriceLabs with Hostaway | 2026-11-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/hostaway) |
| `how-to-integrate-pricelabs-with-hosteeva.md` | How to Integrate PriceLabs with Hosteeva | 2025-11-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hosteeva) |
| `how-to-integrate-pricelabs-with-hostex.md` | How to Integrate PriceLabs with Hostex | 2026-09-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hostex) |
| `how-to-integrate-pricelabs-with-hostflowlab.md` | How to Integrate PriceLabs with HostFlowLab | 2026-09-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hostflowlab) |
| `hostfully.md` | How to Integrate PriceLabs with Hostfully | 2026-08-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/hostfully) |
| `hosthub.md` | How to Integrate PriceLabs with HostHub | 2025-08-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/hosthub) |
| `hostify.md` | How to Integrate PriceLabs with Hostify | 2026-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/hostify) |
| `how-to-integrate-pricelabs-with-hostly.md` | How to integrate PriceLabs with Hostly | 2026-10-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hostly) |
| `how-to-integrate-pricelabs-with-hostplatform.md` | How to Integrate PriceLabs with HostPlatform | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hostplatform) |
| `how-to-integrate-pricelabs-with-hosty.md` | How to Integrate PriceLabs with Hosty | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hosty) |
| `how-to-integrate-pricelabs-with-hotellink.md` | How to Integrate PriceLabs with Hotel Link | 2026-11-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotellink) |
| `how-to-integrate-pricelabs-with-hotelavailabilities.md` | How to Integrate PriceLabs with HotelAvailabilities | 2026-07-13 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelavailabilities) |
| `how-to-integrate-pricelabs-with-hotelgest.md` | How to Integrate PriceLabs with Hotelgest | 2026-09-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelgest) |
| `how-to-integrate-pricelabs-with-hotelia-30-10-2026.md` | How to Integrate PriceLabs with Hotelia | 2026-10-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelia-30-10-2026) |
| `how-to-integrate-pricelabs-with-hotelizer.md` | How to Integrate PriceLabs with Hotelizer | 2026-06-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelizer) |
| `how-to-integrate-pricelabs-with-hotelsync.md` | How to Integrate PriceLabs with HotelSync | 2026-08-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotelsync) |
| `how-to-integrate-pricelabs-with-hotres.md` | How to Integrate PriceLabs with Hotres | 2026-12-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-hotres) |
| `houfy.md` | How to Integrate PriceLabs with Houfy | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/houfy) |
| `icnea.md` | How to Integrate PriceLabs with Icnea | 2026-11-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/icnea) |
| `how-to-integrate-pricelabs-with-idobooking.md` | How to Integrate PriceLabs with IdoBooking | 2026-04-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-idobooking) |
| `igms.md` | How to Integrate PriceLabs with iGMS | 2026-07-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/igms) |
| `how-to-integrate-pricelabs-with-iloca.md` | How to Integrate PriceLabs with Iloca | 2025-08-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-iloca) |
| `how-to-integrate-pricelabs-with-innkeepersadvantage-3-9-2024.md` | How to Integrate PriceLabs with Innkeeper's Advantage | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-innkeepersadvantage-3-9-2024) |
| `ipro.md` | How to Integrate PriceLabs with iPro | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/ipro) |
| `how-to-integrate-pricelabs-with-italianway.md` | How to Integrate PriceLabs with Italianway | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-italianway) |
| `how-to-integrate-pricelabs-with-jurny.md` | How to Integrate PriceLabs with Jurny | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-jurny) |
| `how-to-integrate-pricelabs-with-krewbase.md` | How to Integrate PriceLabs with KrewBase | 2026-12-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-krewbase) |
| `how-to-integrate-pricelabs-with-kross-booking.md` | How to Integrate PriceLabs with Kross Booking | 2026-09-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-kross-booking) |
| `how-to-integrate-pricelabs-with-kunas-18-3-2024.md` | How to Integrate PriceLabs with Kunas | 2026-08-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-kunas-18-3-2024) |
| `lavanda.md` | How to Integrate PriceLabs with Lavanda | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/lavanda) |
| `how-to-integrate-pricelabs-with-liverez.md` | How to Integrate PriceLabs with LiveRez | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-liverez) |
| `lmpm.md` | How to Integrate PriceLabs with LMPM | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/lmpm) |
| `lodgify.md` | How to Integrate PriceLabs with Lodgify | 2026-01-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/lodgify) |
| `lodgix.md` | How to Integrate PriceLabs with Lodgix | 2025-10-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/lodgix) |
| `how-to-integrate-pricelabs-with-loggia.md` | How to Integrate PriceLabs with Loggia | 2026-09-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-loggia) |
| `how-to-integrate-pricelabs-with-loomky-26-10-2026.md` | How to Integrate PriceLabs with Loomky | 2026-11-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-loomky-26-10-2026) |
| `how-to-integrate-pricelabs-with-mangobeds.md` | How to Integrate PriceLabs with Mangobeds | 2026-07-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-mangobeds) |
| `how-to-integrate-pricelabs-with-mapro.md` | How to Integrate PriceLabs with Mapro | 2026-06-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-mapro) |
| `how-to-integrate-pricelabs-with-masteryield.md` | How to Integrate PriceLabs with MasterYield | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-masteryield) |
| `mews.md` | How to Integrate PriceLabs with Mews | 2025-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/mews) |
| `how-to-integrate-pricelabs-with-mini-hotel.md` | How to Integrate Pricelabs with Mini Hotel | 2026-02-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-mini-hotel) |
| `how-to-integrate-pricelabs-with-misterbooking.md` | How to Integrate PriceLabs with MisterBooking | 2026-12-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-misterbooking) |
| `how-to-integrate-pricelabs-with-misterplan-30-8-2023.md` | How to Integrate PriceLabs with MisterPlan | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-misterplan-30-8-2023) |
| `how-to-integrate-pricelabs-with-motopress.md` | How to Integrate PriceLabs with MotoPress | 2026-04-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-motopress) |
| `how-to-integrate-pricelabs-with-my-bookings.md` | How to Integrate PriceLabs with My Bookings | 2026-10-13 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-my-bookings) |
| `how-to-integrate-pricelabs-with-myrent.md` | How to Integrate PriceLabs with MyRent | 2026-01-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-myrent) |
| `how-to-integrate-pricelabs-with-mytourist.md` | How to Integrate PriceLabs with MyTourist | 2025-11-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-mytourist) |
| `how-to-integrate-with-host.md` | How to Integrate with Host | 2026-07-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-with-host) |
| `how-to-integrate-with-millenium-connect.md` | How to Integrate with Millenium Connect | 2026-08-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-with-millenium-connect) |

### dynamic-pricing/integration/general

| File | Title | Updated | Source |
|---|---|---|---|
| `available-integrations.md` | Available Integrations | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/available-integrations) |
| `building-an-integration-with-pricelabs.md` | Building an API integration with PriceLabs | 2026-08-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/building-an-integration-with-pricelabs) |
| `pricelabs-api.md` | Customer API | 2026-06-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-api) |
| `direct-booking-tools-integration-viewing-price-quote-data-in-pricelabs.md` | Direct Booking Tools Integration: Viewing Price Quote Data in PriceLabs | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/direct-booking-tools-integration-viewing-price-quote-data-in-pricelabs) |
| `guide-for-using-both-airbnb-and-booking-with-pricelabs.md` | Guide for using both Airbnb and Booking.com with PriceLabs  | 2026-03-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/guide-for-using-both-airbnb-and-booking-with-pricelabs) |
| `how-to-sync-your-airbnb-and-booking-com-calendars.md` | How to Sync your Airbnb and Booking.com calendars | 2026-03-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-sync-your-airbnb-and-booking-com-calendars) |
| `how-to-use-pricelabs-customer-api-to-send-the-prices-to-wordpress-wix-website.md` | How to use PriceLabs Customer API to send the prices to Wordpress/ Wix website? | 2026-07-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-use-pricelabs-customer-api-to-send-the-prices-to-wordpress-wix-website) |
| `transitioning-between-management-systems.md` | Transitioning between PMS | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/transitioning-between-management-systems) |
| `pms.md` | Using a PMS/Channel Manager to list prices to multiple OTAs | 2025-04-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/pms) |

### dynamic-pricing/integration/n-s

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-integrate-netsinn-with-pricelabs.md` | How to integrate NetsInn with PriceLabs | 2026-12-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-netsinn-with-pricelabs) |
| `how-to-integrate-pricelabs-with-net2rent.md` | How to Integrate PriceLabs with Net2rent | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-net2rent) |
| `newbook.md` | How to Integrate PriceLabs with NewBook | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/newbook) |
| `how-to-integrate-pricelabs-with-nidflow.md` | How to Integrate PriceLabs with NidFlow | 2026-12-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-nidflow) |
| `noe.md` | How to Integrate PriceLabs with Noé | 2026-08-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/no%C3%A9) |
| `octorate.md` | How to Integrate PriceLabs with Octorate | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/octorate) |
| `how-to-integrate-pricelabs-with-host-it.md` | How to Integrate PriceLabs with OkupAI (Host-it) | 2026-01-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-host-it) |
| `how-to-integrate-pricelabs-with-onstay.md` | How to Integrate PriceLabs with OnStay | 2026-12-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-onstay) |
| `ownerrez.md` | How to Integrate PriceLabs with OwnerRez | 2026-09-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/ownerrez) |
| `how-to-integrate-pricelabs-with-panzy.md` | How to Integrate PriceLabs with Panzy | 2026-11-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-panzy) |
| `how-to-integrate-pricelabs-with-passthekeysconnect.md` | How to Integrate PriceLabs with Pass The Keys Connect | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-passthekeysconnect) |
| `how-to-integrate-pricelabs-with-platformstay.md` | How to Integrate PriceLabs with PlatformStay | 2026-07-07 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-platformstay) |
| `how-to-integrate-pricelabs-with-pmsconciergerie.md` | How to Integrate PriceLabs with PMS Conciergerie | 2026-11-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-pmsconciergerie) |
| `how-to-integrate-pricelabs-with-previo.md` | How to Integrate PriceLabs with Previo | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-previo) |
| `how-to-integrate-pricelabs-with-prohostai-21-12-2026.md` | How to Integrate PriceLabs with ProhostAI | 2026-12-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-prohostai-21-12-2026) |
| `how-to-integrate-pricelabs-with-propertystack.md` | How to Integrate PriceLabs with PropertyStack | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-propertystack) |
| `how-to-integrate-pricelabs-with-purestay.md` | How to Integrate PriceLabs with Purestay | 2026-12-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-purestay) |
| `how-to-integrate-pricelabs-with-qloapps-cm.md` | How to Integrate PriceLabs with QloApps Channel Manager | 2026-03-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-qloapps-cm) |
| `how-to-integrate-pricelabs-with-quartoverde.md` | How to Integrate PriceLabs with QuartoVerde(LodgeHog) | 2026-12-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-quartoverde) |
| `how-to-integrate-pricelabs-with-quovaipms.md` | How to Integrate PriceLabs with Quovai PMS | 2025-08-13 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-quovaipms) |
| `how-to-integrate-pricelabs-with-rentalls.md` | How to Integrate PriceLabs with Rentalls | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rentalls) |
| `how-to-integrate-pricelabs-with-rentalready.md` | How to Integrate PriceLabs with RentalReady | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rentalready) |
| `rentals-united.md` | How to Integrate PriceLabs with Rentals United | 2026-02-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/rentals-united) |
| `how-to-integrate-pricelabs-with-rentalwise.md` | How to Integrate PriceLabs with RentalWise | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rentalwise) |
| `how-to-integrate-pricelabs-with-rentdari.md` | How to Integrate PriceLabs with Rentdari | 2026-05-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rentdari) |
| `how-to-integrate-pricelabs-with-rentibly.md` | How to Integrate PriceLabs with Rentibly | 2026-08-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rentibly) |
| `rentilo.md` | How to Integrate PriceLabs with Rentlio | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/rentilo) |
| `resharmonics.md` | How to Integrate PriceLabs with res:harmonics | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/resharmonics) |
| `how-to-integrate-pricelabs-with-resly.md` | How to Integrate PriceLabs with Resly | 2025-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-resly) |
| `how-to-integrate-pricelabs-with-resnexus.md` | How to Integrate PriceLabs with ResNexus | 2026-02-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-resnexus) |
| `how-to-integrate-pricelabs-with-rezstream.md` | How to Integrate PriceLabs with rezStream | 2026-03-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rezstream) |
| `how-to-integrate-pricelabs-with-rms.md` | How to Integrate PriceLabs with RMS Cloud | 2026-05-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rms) |
| `how-to-integrate-pricelabs-with-rns-4-7-2024.md` | How to Integrate PriceLabs with RNS | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rns-4-7-2024) |
| `how-to-integrate-pricelabs-with-roomadmin.md` | How to Integrate PriceLabs with RoomAdmin | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomadmin) |
| `how-to-integrate-pricelabs-with-roomboss.md` | How to Integrate PriceLabs with Roomboss | 2026-11-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomboss) |
| `how-to-integrate-pricelabs-with-roomcloud.md` | How to Integrate PriceLabs with RoomCloud | 2026-03-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomcloud) |
| `how-to-integrate-pricelabs-with-roomraccoon.md` | How to Integrate PriceLabs with RoomRaccoon | 2026-08-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomraccoon) |
| `how-to-integrate-pricelabs-with-roomsoft.md` | How to Integrate PriceLabs with RoomSoft | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-roomsoft) |
| `how-to-integrate-pricelabs-with-rrgdeals.md` | How to Integrate PriceLabs with RRG Deals | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-rrgdeals) |
| `how-to-integrate-pricelabs-with-sabeeapp-19-10-2023.md` | How to Integrate PriceLabs with SabeeApp | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-sabeeapp-19-10-2023) |
| `how-to-integrate-pricelabs-with-scidoo.md` | How to Integrate PriceLabs with Scidoo | 2026-04-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-scidoo) |
| `how-to-integrate-pricelabs-with-search-and-stay.md` | How to Integrate PriceLabs with Search And Stay | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-search-and-stay) |
| `secra.md` | How to Integrate PriceLabs with Secra | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/secra) |
| `how-to-integrate-pricelabs-with-sejovia.md` | How to integrate PriceLabs with Sejovia | 2026-10-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-sejovia) |
| `how-to-integrate-pricelabs-with-sherlock-pms.md` | How to Integrate PriceLabs with Sherlock PMS | 2026-01-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-sherlock-pms) |
| `how-to-integrate-pricelabs-with-shopbnb-25-10-2023.md` | How to Integrate PriceLabs with ShopSTR | 2025-12-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-shopbnb-25-10-2023) |
| `how-to-integrate-pricelabs-with-sibo.md` | How to Integrate PriceLabs with Sibo | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-sibo) |
| `how-to-integrate-pricelabs-with-smartorder.md` | How to Integrate PriceLabs with Smart Order | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-smartorder) |
| `bookingsync.md` | How to Integrate PriceLabs with Smily (formerly BookingSync) | 2026-05-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/bookingsync) |
| `smoobu.md` | How to Integrate PriceLabs with Smoobu | 2026-11-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/smoobu) |
| `staah.md` | How to Integrate PriceLabs with STAAH | 2026-07-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/staah) |
| `how-to-integrate-pricelabs-with-staycore.md` | How to Integrate PriceLabs with Stay'Core | 2026-10-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-staycore) |
| `how-to-integrate-pricelabs-with-stayflexi.md` | How to Integrate PriceLabs with StayFlexi | 2026-10-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-stayflexi) |
| `how-to-integrate-pricelabs-with-stayhub.md` | How to Integrate PriceLabs with Stayhub | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-stayhub) |
| `how-to-integrate-pricelabs-with-staykit.md` | How to Integrate PriceLabs with Staykit | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-staykit) |
| `how-to-integrate-pricelabs-with-staynow365.md` | How to Integrate PriceLabs with StayNow365 | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-staynow365) |
| `how-to-integrate-pricelabs-with-stayntouch.md` | How to Integrate PriceLabs with Stayntouch | 2026-05-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-stayntouch) |
| `stays.md` | How to Integrate PriceLabs with Stays.net | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/stays) |
| `streamline.md` | How to Integrate PriceLabs with Streamline | 2026-12-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/streamline) |
| `how-to-integrate-pricelabs-with-suiteclerk.md` | How to Integrate PriceLabs with SuiteClerk | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-suiteclerk) |
| `supercontrol.md` | How to Integrate PriceLabs with SuperControl | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/supercontrol) |
| `how-to-integrate-pricelabs-with-superhote.md` | How to Integrate PriceLabs with SuperHote | 2026-10-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-superhote) |
| `how-to-integrate-pricelabs-with-sympl.md` | How to Integrate PriceLabs with Sympl | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-sympl) |
| `how-to-integrate-pricelabs-with-symplehost.md` | How to Integrate PriceLabs with SympleHost | 2026-09-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-symplehost) |
| `how-to-integrate-pricelabs-with-sejourdirect.md` | How to Integrate PriceLabs with Séjour Direct | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-s%C3%A9jourdirect) |
| `how-to-integrate-savvybutler-with-pricelabs.md` | How to integrate SavvyButler with PriceLabs | 2026-11-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-savvybutler-with-pricelabs) |
| `how-to-integrate-with-pxsol.md` | How to Integrate with Pxsol | 2026-04-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-with-pxsol) |

### dynamic-pricing/integration/t-z

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-integrate-pricelabs-with-tabivista.md` | How to Integrate PriceLabs with TabiVista | 2026-11-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-tabivista) |
| `talkguest.md` | How to Integrate PriceLabs with Talkguest | 2026-02-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/talkguest) |
| `how-to-integrate-pricelabs-with-thehosthub.md` | How to Integrate PriceLabs with The Host Hub | 2026-05-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-thehosthub) |
| `how-to-integrate-thinkreservations-with-pricelabs.md` | How to Integrate PriceLabs with ThinkReservations | 2026-11-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-thinkreservations-with-pricelabs) |
| `tokeet.md` | How to Integrate PriceLabs with Tokeet | 2025-08-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/tokeet) |
| `track.md` | How to Integrate PriceLabs with Track Hospitality | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/track) |
| `how-to-integrate-pricelabs-with-travelstaytion.md` | How to Integrate PriceLabs with TravelStaytion PMS | 2026-02-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-travelstaytion) |
| `how-to-integrate-pricelabs-with-ulyses-suite.md` | How to Integrate PriceLabs with Ulyses Suite | 2026-08-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ulyses-suite) |
| `how-to-integrate-pricelabs-with-unpaqd.md` | How to Integrate PriceLabs with Unpaqd | 2026-09-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-unpaqd) |
| `how-to-integrate-pricelabs-with-update247.md` | How to Integrate PriceLabs with Update247 | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-update247) |
| `uplisting.md` | How to Integrate PriceLabs with Uplisting | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/uplisting) |
| `how-to-integrate-pricelabs-with-vacationrentpro.md` | How to Integrate PriceLabs with Vacation RentPro | 2026-04-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-vacationrentpro) |
| `vanio-ai.md` | How to Integrate PriceLabs with Vanio AI (formerly FantasticStay) | 2026-01-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/vanio-ai) |
| `how-to-integrate-pricelabs-with-vesta.md` | How to Integrate PriceLabs with Vesta | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-vesta) |
| `virtual-resort-manager.md` | How to Integrate PriceLabs with Virtual Resort Manager | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/virtual-resort-manager) |
| `how-to-integrate-pricelabs-with-voffice.md` | How to Integrate PriceLabs with vOffice  | 2026-12-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-voffice) |
| `how-to-integrate-pricelabs-with-vr-bookings.md` | How to Integrate PriceLabs with VR Bookings | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-vr-bookings) |
| `vrbo.md` | How to Integrate PriceLabs with Vrbo | 2026-09-13 | [link](https://help.pricelabs.co/portal/en/kb/articles/vrbo) |
| `how-to-integrate-pricelabs-with-wacheckin.md` | How to Integrate PriceLabs with WA Checkin | 2025-12-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-wacheckin) |
| `how-to-integrate-pricelabs-with-webhotelier.md` | How to Integrate PriceLabs with WebHotelier | 2025-08-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-webhotelier) |
| `how-to-integrate-pricelabs-with-webready.md` | How to Integrate PriceLabs with WebReady | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-webready) |
| `how-to-integrate-pricelabs-with-wechalet.md` | How to Integrate Pricelabs with WeChalet | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-wechalet) |
| `how-to-integrate-pricelabs-with-welkey.md` | How to Integrate PriceLabs with Welkey | 2026-11-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-welkey) |
| `how-to-integrate-pricelabs-with-woodoo.md` | How to Integrate PriceLabs with Woodoo | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-woodoo) |
| `how-to-integrate-pricelabs-with-xentrapms.md` | How to Integrate PriceLabs with Xentra | 2026-11-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-xentrapms) |
| `how-to-integrate-pricelabs-with-ycs-24-9-2026.md` | How to Integrate PriceLabs with Yanolja Cloud Solution (eZee) | 2026-11-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-ycs-24-9-2026) |
| `yieldplanet.md` | How to Integrate PriceLabs with YieldPlanet | 2026-12-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/yieldplanet) |
| `ynnovbooking.md` | How to Integrate PriceLabs with Ynnov | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/ynnovbooking) |
| `how-to-integrate-pricelabs-with-youandhost.md` | How to Integrate PriceLabs with YouAndHost | 2026-11-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-youandhost) |
| `how-to-integrate-pricelabs-with-zak.md` | How to Integrate PriceLabs with ZaK (Wubook) | 2025-12-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-zak) |
| `zeevou.md` | How to Integrate PriceLabs with Zeevou | 2026-05-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/zeevou) |
| `how-to-integrate-pricelabs-with-zenhost.md` | How to Integrate PriceLabs with ZenHost | 2026-07-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-zenhost) |
| `how-to-integrate-pricelabs-with-zobooq.md` | How to Integrate PriceLabs with Zobooq | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-pricelabs-with-zobooq) |
| `how-to-integrate-qontaktly-with-pricelabs.md` | How to Integrate Qontaktly with PriceLabs | 2026-10-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-qontaktly-with-pricelabs) |
| `how-to-integrate-vayhaven-with-pricelabs.md` | How to Integrate Vayhaven with PriceLabs | 2026-11-19 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-vayhaven-with-pricelabs) |
| `how-to-integrate-vezpa-with-pricelabs.md` | How to Integrate Vezpa with PriceLabs | 2026-11-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-vezpa-with-pricelabs) |
| `how-to-integrate-welcomate-with-pricelabs.md` | How to Integrate WelcoMate with PriceLabs | 2026-12-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-welcomate-with-pricelabs) |
| `how-to-integrate-yallahost-with-pricelabs.md` | How to Integrate YallaHost with PriceLabs | 2026-11-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-yallahost-with-pricelabs) |

### dynamic-pricing/manage-listings

| File | Title | Updated | Source |
|---|---|---|---|
| `combined-listings.md` | Combined Listings | 2026-09-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/combined-listings) |
| `mapping-listings.md` | Mapping Listings From Different Channels | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings) |
| `mapping-listings-within-the-channels-same-pms-mapping.md` | Multi-unit Mapping  | 2026-03-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/mapping-listings-within-the-channels-same-pms-mapping) |
| `understanding-manage-listings-page.md` | Understanding the Manage Listings Page | 2026-09-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-manage-listings-page) |

### dynamic-pricing/multicalendar

| File | Title | Updated | Source |
|---|---|---|---|
| `multicalendar.md` | Understanding the PriceLabs Multi Calendar | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/multicalendar) |

### dynamic-pricing/price-calculations

| File | Title | Updated | Source |
|---|---|---|---|
| `ai-insights-neighborhood-data.md` | 'AI Insights' in Neighborhood Data: Understanding Price and Occupancy charts | 2025-04-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/ai-insights-neighborhood-data) |
| `events-holidays-and-high-demand-dates.md` | Events, Holidays, and High-Demand Dates | 2026-03-05 | [link](https://help.pricelabs.co/portal/en/kb/articles/events-holidays-and-high-demand-dates) |
| `how-is-pricing-calculated.md` | How Are the Price Recommendations Calculated? | 2026-06-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-is-pricing-calculated) |
| `how-pricelabs-dynamic-pricing-strategy-can-affect-your-airbnb-ranking.md` | How Pricelabs Dynamic Pricing can affect your Airbnb ranking | 2025-04-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-pricelabs-dynamic-pricing-strategy-can-affect-your-airbnb-ranking) |
| `how-pricelabs-handles-event-pricing.md` | How PriceLabs Handles Event Pricing? | 2025-04-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-pricelabs-handles-event-pricing) |
| `competition-pricing.md` | How should you price compared to your competition? | 2025-04-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/competition-pricing) |
| `listing-market-data.md` | Listing Neighborhood Data | 2026-11-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-market-data) |
| `mid-term-rentals-mtr-default-customization.md` | Mid-Term Rentals (MTR) - Default Pricing | 2026-10-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/mid-term-rentals-mtr-default-customization) |
| `pacing-factor.md` | Pacing Factor | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/pacing-factor) |
| `percentile-distribution.md` | Percentile Distribution | 2025-04-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/percentile-distribution) |
| `recommendation-nudges.md` | Pricing Recommendation Nudges | 2026-03-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/recommendation-nudges) |
| `using-vrbo-data-for-your-dynamic-pricing.md` | Using Vrbo data for your dynamic pricing!  | 2026-09-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/using-vrbo-data-for-your-dynamic-pricing) |
| `what-is-historical-data.md` | What is Historical Data and How Do We Use It? | 2025-09-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-is-historical-data) |

### dynamic-pricing/pricelabs-for-hotels

| File | Title | Updated | Source |
|---|---|---|---|
| `real-time-sync.md` | Booking Surge Protection | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/real-time-sync) |
| `creating-reports-tailored-to-your-hotel-report-builder.md` | Creating Reports Tailored to Your Hotel (Report Builder) | 2025-05-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-reports-tailored-to-your-hotel-report-builder) |
| `group-booking-quote-calculator.md` | Group Quotation Calculator: Quote Group Bookings with Confidence | 2026-12-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/group-booking-quote-calculator) |
| `listing-hotel-data.md` | Hotel Rate Shopper (Listing Hotel Data) | 2026-10-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-hotel-data) |
| `copying-comp-sets-across-room-types-listings.md` | Hotel Rate Shopper - Copying Comp Sets Across Room Types/Listings | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/copying-comp-sets-across-room-types-listings) |
| `hotels-default-customization.md` | Hotels - Default Customization | 2026-02-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/hotels-default-customization) |
| `setting-up-hotel-listings-in-pricelabs.md` | Hotels - Initial Setup | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/setting-up-hotel-listings-in-pricelabs) |
| `customizations-for-hotel.md` | Hotels - Pricing Customizations | 2026-08-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/customizations-for-hotel) |
| `setting-you.md` | Hotels – Setting the Base Price for a Room Type | 2026-11-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/setting-you) |
| `intra-day-portfolio-occupancy-based-adjustments.md` | Intra-day Portfolio Occupancy-Based Adjustments | 2026-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/intra-day-portfolio-occupancy-based-adjustments) |
| `portfolio-momentum.md` | Portfolio Momentum | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-momentum) |
| `pricelabs-for-hotels.md` | PriceLabs for Hotels | 2025-06-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-for-hotels) |
| `recommended-hotel-pricing-settings-to-maximize-revenue-performance.md` | Recommended Hotel Pricing Settings to Maximize Revenue Performance | 2026-08-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/recommended-hotel-pricing-settings-to-maximize-revenue-performance) |
| `portfolio-analytics-for-hotels.md` | Using Portfolio Analytics for Hotels | 2026-03-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-for-hotels) |

### dynamic-pricing/pricing-dashboard

| File | Title | Updated | Source |
|---|---|---|---|
| `booking-insights-tab.md` | Booking Insights Tab | 2025-08-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/booking-insights-tab) |
| `different-prices-on-your-calendar-explained.md` | Different Prices on Your Calendar - Price Explanation | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/different-prices-on-your-calendar-explained) |
| `how-to-filter-listings-in-your-dashboard.md` | How to filter listings in your dashboard? | 2025-11-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-filter-listings-in-your-dashboard) |
| `performance-metrics.md` | Performance Metrics on PriceLabs Dashboard and Multi Calendar | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/performance-metrics) |
| `pricing-calendar.md` | Understanding the Pricing Calendar | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-calendar) |
| `understanding-your-dashboard.md` | Understanding Your Pricing Dashboard | 2026-12-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-your-dashboard) |
| `what-do-the-colors-mean-a-guide-to-pricelabs-calendar-color-coding.md` | What Do the Colors Mean? A Guide to PriceLabs Calendar Color-Coding | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-do-the-colors-mean-a-guide-to-pricelabs-calendar-color-coding) |

### dynamic-pricing/pricing-strategies

| File | Title | Updated | Source |
|---|---|---|---|
| `airbnb-fee-structure-migration-tool.md` | Airbnb Fee Structure Migration Tool | 2026-09-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/airbnb-fee-structure-migration-tool) |
| `how-to-get-seasonal-prices-right-in-pricelabs.md` | How to Get Seasonal Prices Right in PriceLabs? | 2025-09-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-get-seasonal-prices-right-in-pricelabs) |
| `how-to-think-about-and-come-up-with-monthly-discounts.md` | How to think about and come up with monthly discounts? | 2024-08-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-think-about-and-come-up-with-monthly-discounts) |
| `preventing-gaps.md` | Preventing Gap Creation Using Minimum Stay Settings | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/preventing-gaps) |
| `pricelabs-for-remote-listings.md` | PriceLabs for Remote Listings | 2025-02-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-for-remote-listings) |
| `combined-listings-18-7-2024.md` | Pricing for Combined Listings using PriceLabs | 2025-11-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/combined-listings-18-7-2024) |
| `pricing-recipe-for-new-airbnb-hosts-using-pricelabs-11-9-2024.md` | Pricing Recipe for New Airbnb Hosts Using PriceLabs | 2025-01-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-recipe-for-new-airbnb-hosts-using-pricelabs-11-9-2024) |
| `pricing-recipe-using-booking-curves-a-step-by-step-guide.md` | Pricing Recipe Using Booking Curves: A Step-by-Step Guide | 2024-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricing-recipe-using-booking-curves-a-step-by-step-guide) |
| `understanding-price-gouging-laws.md` | Understanding Price Gouging Laws and Your Pricing Strategy | 2026-05-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-price-gouging-laws) |
| `using-pricelabs-for-mid-term-rentals.md` | Using PriceLabs for Midterm Rentals | 2026-06-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/using-pricelabs-for-mid-term-rentals) |
| `rate-plan.md` | Using Rate Plans to Customize Pricing and Packages | 2026-09-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/rate-plan) |
| `what-to-do-after-finishing-your-free-trial-a-step-by-step-guide-to-optimize-your-listings.md` | What to Do After Finishing Your Free Trial: A Step-by-Step Guide to Optimize Your Listings | 2025-01-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-to-do-after-finishing-your-free-trial-a-step-by-step-guide-to-optimize-your-listings) |

## Getting Started with PriceLabs

### getting-started-with-pricelabs

| File | Title | Updated | Source |
|---|---|---|---|
| `getting-started.md` | Creating an Account and Importing Listings | 2026-08-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/getting-started) |
| `does-pricelabs-cover-my-area.md` | Does PriceLabs cover my area? | 2026-11-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/does-pricelabs-cover-my-area) |
| `getting-started-with-pricelabs-a-comprehensive-guide.md` | Getting Started with PriceLabs - A Comprehensive Guide | 2025-12-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-pricelabs-a-comprehensive-guide) |
| `how-to-integrate-otto-with-pricelabs.md` | How to integrate Otto with PriceLabs | 2026-12-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-integrate-otto-with-pricelabs) |
| `pricelabs-training-on-how-to-use.md` | Training Sessions on How to Use PriceLabs and Get the Best Out of it! | 2025-06-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-training-on-how-to-use) |
| `what-is-dynamic-pricing-and-how-to-use-it.md` | What is Dynamic Pricing and how to use it? | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-is-dynamic-pricing-and-how-to-use-it) |
| `what-is-market-dashboard-and-why-to-use-it.md` | What is Market Dashboard and how to use it? | 2026-11-12 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-is-market-dashboard-and-why-to-use-it) |
| `what-is-portfolio-analytics-and-how-to-use-it-2-1-2024.md` | What is Portfolio Analytics and how to use it? | 2025-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/what-is-portfolio-analytics-and-how-to-use-it-2-1-2024) |

## Listing Optimizer

### listing-optimizer

| File | Title | Updated | Source |
|---|---|---|---|
| `how-to-add-a-listing-on-the-listing-optimizer.md` | How to Add a Listing on the Listing Optimizer | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-add-a-listing-on-the-listing-optimizer) |
| `how-to-re-run-a-listing.md` | How to Re-run a Listing | 2026-05-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-re-run-a-listing) |
| `listing-optimizer-dashboard.md` | How To Use Listing Optimizer Dashboard | 2026-02-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-optimizer-dashboard) |
| `introduction-to-listing-optimizer.md` | Introduction  to Listing Optimizer | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/introduction-to-listing-optimizer) |
| `listing-overview-page.md` | Listing Overview Page | 2026-12-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-overview-page) |
| `ranking-overview-page.md` | Ranking Overview Page | 2026-08-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/ranking-overview-page) |
| `review-summary-and-review-intelligence-in-listing-optimizer.md` | Review Intelligence in Listing Optimizer | 2026-12-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/review-summary-and-review-intelligence-in-listing-optimizer) |
| `competitor-overview-page.md` | Top Performer Insights Tab | 2026-02-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/competitor-overview-page) |
| `understanding-how-we-grade-your-listing-quality.md` | Understanding How We Grade Your Listing Quality | 2025-12-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-how-we-grade-your-listing-quality) |

## Market Research

### market-dashboards/market-dashboard

| File | Title | Updated | Source |
|---|---|---|---|
| `new-ai-features-in-market-dashboards.md` | AI Features in Market Dashboards | 2025-05-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/new-ai-features-in-market-dashboards) |
| `creating-a-market-dashboard.md` | Creating a Market Dashboard | 2026-10-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-a-market-dashboard) |
| `market-dashboard-how-to-create-and-apply-custom-compsets.md` | How to Create and View Custom Compsets | 2026-12-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-how-to-create-and-apply-custom-compsets) |
| `how-to-use-comp-sets-for-benchmarking.md` | How to Use Comp Sets for Benchmarking | 2025-10-02 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-use-comp-sets-for-benchmarking) |
| `introduction-to-market-dashboards.md` | Introduction to Market Dashboards | 2026-06-09 | [link](https://help.pricelabs.co/portal/en/kb/articles/introduction-to-market-dashboards) |
| `market-dashboard-in-action-real-life-applications-and-case-studies.md` | Market Dashboard in Action: Real-Life Applications and Case Studies | 2026-12-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-in-action-real-life-applications-and-case-studies) |
| `market-dashboard-methodology-data-sources-and-processing.md` | Market Dashboard Methodology: Data Sources and Processing | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-methodology-data-sources-and-processing) |
| `market-dashboard-use-cases.md` | Market Dashboard Use Cases | 2026-06-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-use-cases) |
| `market-dashboard-use-case-guided-templates.md` | Market Dashboard: Use Case Guided Templates | 2026-08-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-use-case-guided-templates) |
| `amenities.md` | Market Dashboards - Amenities | 2025-05-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/amenities) |
| `market-dashboards-booking-curves.md` | Market Dashboards - Booking Curves | 2025-06-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboards-booking-curves) |
| `key-performance-indicators.md` | Market Dashboards - Key Performance Indicators | 2025-06-10 | [link](https://help.pricelabs.co/portal/en/kb/articles/key-performance-indicators) |
| `los-booking-window.md` | Market Dashboards - Length of Stay versus Booking Window | 2026-02-21 | [link](https://help.pricelabs.co/portal/en/kb/articles/los-booking-window) |
| `listing-map-compsets.md` | Market Dashboards - Listing Map and Comp Sets | 2025-10-01 | [link](https://help.pricelabs.co/portal/en/kb/articles/listing-map-compsets) |
| `market-dashboards-market-summary.md` | Market Dashboards - Market Summary | 2025-05-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboards-market-summary) |
| `policies-fees.md` | Market Dashboards - Policies and Fees | 2025-05-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/policies-fees) |
| `price-occupancy-trends.md` | Market Dashboards - Price and Occupancy Trends | 2025-05-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/price-occupancy-trends) |
| `market-dashboard-methodology-terminology.md` | Market Dashboards: Glossary of Terms | 2025-01-16 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-methodology-terminology) |
| `understanding-comp-sets-in-pricelabs-a-comprehensive-guide.md` | Understanding Comp Sets in PriceLabs: A Comprehensive Guide | 2025-08-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-comp-sets-in-pricelabs-a-comprehensive-guide) |
| `market-intel-dashboard.md` | Understanding the Market Dashboards | 2026-02-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-intel-dashboard) |

### market-dashboards/mr-faqs

| File | Title | Updated | Source |
|---|---|---|---|
| `market-dashboard-faqs.md` | Market Dashboard FAQs | 2026-08-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-faqs) |
| `market-dashboard-vs-revenue-estimator-pro.md` | Market Dashboard vs Revenue Estimator Pro | 2025-05-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-vs-revenue-estimator-pro) |
| `rev-estimator-pro-faqs.md` | Revenue Estimator Pro FAQs | 2025-05-06 | [link](https://help.pricelabs.co/portal/en/kb/articles/rev-estimator-pro-faqs) |

### market-dashboards/revenue-estimator-pro

| File | Title | Updated | Source |
|---|---|---|---|
| `add-revenue-estimator-widget-to-your-website.md` | Add Revenue Estimator Widget to Your Website | 2026-07-30 | [link](https://help.pricelabs.co/portal/en/kb/articles/add-revenue-estimator-widget-to-your-website) |
| `creating-a-revenue-estimate.md` | Creating a Revenue Estimate | 2026-04-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-a-revenue-estimate) |
| `understanding-getting-started-pricelabs-revenue-estimator-pro.md` | Getting Started with PriceLabs’ Revenue Estimator Pro | 2026-11-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-getting-started-pricelabs-revenue-estimator-pro) |
| `revenue-estimator-pro-methodology.md` | Revenue Estimator Pro Methodology | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/revenue-estimator-pro-methodology) |

## Portfolio Analytics

### portfolio-analytics/basics

| File | Title | Updated | Source |
|---|---|---|---|
| `how-metrics-in-portfolio-analytics-are-calculated-depending-selection-scenario.md` | How Metrics In Portfolio Analytics are Calculated Depending Selection Scenario | 2026-07-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-metrics-in-portfolio-analytics-are-calculated-depending-selection-scenario) |
| `making-the-most-of-the-data-visualizations-in-pricelabs.md` | Making the most of the data visualizations in PriceLabs! | 2025-05-08 | [link](https://help.pricelabs.co/portal/en/kb/articles/making-the-most-of-the-data-visualizations-in-pricelabs) |
| `portfolio-analytics-terminology.md` | Portfolio Analytics : Terminology | 2025-04-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-terminology) |
| `portfolio-analytics-integrations.md` | Portfolio Analytics Availability | 2026-08-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-integrations) |
| `portfolio-analytics.md` | Portfolio Analytics: Spot Actionable Trends In Your Bookings | 2025-04-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics) |
| `refresh-reservations-data-in-portfolio-analytics.md` | Refresh Reservations Data in Portfolio Analytics | 2025-08-28 | [link](https://help.pricelabs.co/portal/en/kb/articles/refresh-reservations-data-in-portfolio-analytics) |
| `revenue-calculations-by-pms.md` | Revenue Calculations by PMS | 2026-09-04 | [link](https://help.pricelabs.co/portal/en/kb/articles/revenue-calculations-by-pms) |
| `upload-reservations-using-csv-in-portfolio-analytics.md` | Upload Reservations Using CSV in Portfolio Analytics | 2026-07-23 | [link](https://help.pricelabs.co/portal/en/kb/articles/upload-reservations-using-csv-in-portfolio-analytics) |

### portfolio-analytics/bookings-report

| File | Title | Updated | Source |
|---|---|---|---|
| `bookings-table-in-portfolio-analytics.md` | Bookings Report in Portfolio Analytics | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/bookings-table-in-portfolio-analytics) |

### portfolio-analytics/kpis-historic-reports

| File | Title | Updated | Source |
|---|---|---|---|
| `how-can-i-utilize-portfolio-analytics-kpis-historic-reports-a-compilation-of-case-uses.md` | Decoding Portfolio Analytics: How KPI & Historic Report Drive Smarter Decisions (A Compilation of Case Uses) | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-can-i-utilize-portfolio-analytics-kpis-historic-reports-a-compilation-of-case-uses) |
| `portfolio-analytics-kpi.md` | Portfolio Analytics: KPIs & Historic Reports | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-kpi) |

### portfolio-analytics/owner-analytics

| File | Title | Updated | Source |
|---|---|---|---|
| `creating-owner-analytics-dashboards.md` | Creating Owner Analytics Dashboards | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/creating-owner-analytics-dashboards) |
| `setting-up-and-managing-goals-beta.md` | Setting Up and Managing Goals  | 2026-12-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/setting-up-and-managing-goals-beta) |
| `understanding-owner-analytics-dashboard.md` | Understanding Owner Analytics Dashboard | 2026-11-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/understanding-owner-analytics-dashboard) |

### portfolio-analytics/pacing-reports

| File | Title | Updated | Source |
|---|---|---|---|
| `mastering-portfolio-analytics-using-pacing-reports-to-track-and-adapt.md` | Mastering Portfolio Analytics: Using Pacing Reports to Track and Adapt (A Compilation of Case Uses) | 2025-04-11 | [link](https://help.pricelabs.co/portal/en/kb/articles/mastering-portfolio-analytics-using-pacing-reports-to-track-and-adapt) |
| `portfolio-analytics-14-12-2023.md` | Portfolio Analytics: Pacing Reports | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/portfolio-analytics-14-12-2023) |

### portfolio-analytics/report-builder-1

| File | Title | Updated | Source |
|---|---|---|---|
| `a-complete-guide-to-report-builder-metrics.md` | A Guide to Report Builder Metrics | 2026-12-22 | [link](https://help.pricelabs.co/portal/en/kb/articles/a-complete-guide-to-report-builder-metrics) |
| `ai-insights-in-report-builder.md` | AI Insights in Report Builder | 2026-04-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/ai-insights-in-report-builder) |
| `forecasting-with-report-builder.md` | Forecasting with Report Builder | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/forecasting-with-report-builder) |
| `getting-started-with-report-builder.md` | Getting Started with Report Builder | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/getting-started-with-report-builder) |
| `how-are-market-values-populated-in-report-builder.md` | How are Market Values Populated in Report Builder | 2026-09-17 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-are-market-values-populated-in-report-builder) |
| `report-builder-excel-formulas-for-custom-metrics.md` | Report Builder: Excel Formulas for Custom Metrics | 2026-02-03 | [link](https://help.pricelabs.co/portal/en/kb/articles/report-builder-excel-formulas-for-custom-metrics) |
| `scheduling-report-emails-in-report-builder.md` | Scheduling Report Emails in Report Builder | 2026-08-27 | [link](https://help.pricelabs.co/portal/en/kb/articles/scheduling-report-emails-in-report-builder) |

## Pricing and Billing

### pricing-and-billing

| File | Title | Updated | Source |
|---|---|---|---|
| `sales-tax.md` | Billing Sales Tax / VAT / GST (Common Questions) | 2026-08-31 | [link](https://help.pricelabs.co/portal/en/kb/articles/sales-tax) |
| `how-much-does-pricelabs-costs.md` | How much does PriceLabs cost after the trial ends?  | 2026-12-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-much-does-pricelabs-costs) |
| `adding-or-revising-credit-card-information.md` | How to add a payment method and resolve payment declines | 2026-10-15 | [link](https://help.pricelabs.co/portal/en/kb/articles/adding-or-revising-credit-card-information) |
| `updating-billing-information.md` | How to add company name, billing address or tax id to the invoice? | 2026-08-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/updating-billing-information) |
| `how-to-opt-for-a-subscription-bundle.md` | How to opt for a Subscription Bundle | 2026-08-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/how-to-opt-for-a-subscription-bundle) |
| `pausing-your-subscription.md` | How to Pause, Cancel, or Delete your PriceLabs account? | 2026-06-29 | [link](https://help.pricelabs.co/portal/en/kb/articles/pausing-your-subscription) |
| `billing.md` | PriceLabs Dynamic Pricing: Billing, Subscription, and Invoices | 2026-08-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/billing) |
| `pricelabs-dynamic-pricing-percentage-billing.md` | PriceLabs Dynamic Pricing: Percentage Billing | 2026-09-20 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-dynamic-pricing-percentage-billing) |
| `pricelabs-listing-optimizer-billing-subscription-cancellation-and-invoices.md` | PriceLabs Listing Optimizer: Billing, Subscription, Cancellation and Invoices | 2026-08-24 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-listing-optimizer-billing-subscription-cancellation-and-invoices) |
| `market-dashboard-billing-and-subscription.md` | PriceLabs Market Dashboard: Billing, Subscription, Cancellation, and Invoices | 2026-08-26 | [link](https://help.pricelabs.co/portal/en/kb/articles/market-dashboard-billing-and-subscription) |
| `pricelabs-revenue-estimator-api-and-revenue-estimator-widget-billing-subscription-cancellation-and-invoices.md` | PriceLabs Revenue Estimator API and Revenue Estimator Widget: Billing, Subscription, Cancellation and Invoices | 2026-08-18 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-revenue-estimator-api-and-revenue-estimator-widget-billing-subscription-cancellation-and-invoices) |
| `pricelabs-revenue-estimator-pro-billing-subscription-cancellation-and-invoices.md` | PriceLabs Revenue Estimator Pro: Billing, Subscription, Cancellation and Invoices | 2026-08-25 | [link](https://help.pricelabs.co/portal/en/kb/articles/pricelabs-revenue-estimator-pro-billing-subscription-cancellation-and-invoices) |
| `your-pricelabs-referral-code.md` | Refer & Earn: refer friends and get PriceLabs credit | 2026-10-14 | [link](https://help.pricelabs.co/portal/en/kb/articles/your-pricelabs-referral-code) |
