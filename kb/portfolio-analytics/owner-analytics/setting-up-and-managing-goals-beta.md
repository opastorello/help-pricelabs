---
title: "Setting Up and Managing Goals "
permalink: "setting-up-and-managing-goals-beta"
article_id: "388498000541216380"
source: "https://help.pricelabs.co/portal/en/kb/articles/setting-up-and-managing-goals-beta"
category: "portfolio-analytics/owner-analytics"
updated: "2026-12-22"
created: "2026-06-05"
tags: "pricelabs goal setup"
---

# Setting Up and Managing Goals 

The **PriceLabs Goal Setup** feature provides a simple and data-driven way to set and manage goals for your portfolio. Rather than relying solely on manual entry, this tool provides simultaneous goal suggestions based on real-time market data, forecasts, and historical performance. This lets you save time, set realistic targets, and easily track your performance.

Please note that this does not affect anything on Dynamic Pricing, including the base price. Goal setup is purely for reporting.
## How to Access the Goals Setup Panel

You can easily access the Goal setup panel from:
1. Navigate to any of the pages: Pricing Dashboard, Multi-Calendar, Report Builder, Owner Analytics pages.
2. Click on the Manage Goals button.
3. Clicking this button opens up the Goal Setup panel, as shown in the interface below.

![image](https://help.pricelabs.co/galleryDocuments/edbsn198d8b9b5b0443c408b740fea2e96d064ddc75bdf671e530e6be545af90c708a098f4884ad390a96169fc7b53286eddc?inline=true)

## Before You Start

1. To help identify the best or achievable goal to set, you can also first try: [**Forecasting with Report Builder
**](https://help.pricelabs.co/portal/en/kb/articles/forecasting-with-report-builder#Key_Features)
2. Setting up goals is only available for independent listings and parent listings (along with their child listings from same PMS as these are often multi-units as individual listings). However, child listings from different PMSs are not available in the filters/ list of listings in goal setup panel because one listing should have just 1 goal to ensure that there are no discrepancies.

##
How to Set Your Goals
Within the panel, you can see your listings in one place and set monthly targets.

### Method 1: Using Smart Data Sources or Manual Entry

1. Locate the listing, group, or account you want to update and click the Edit icon next to the name.
2. You are given five distinct data sources to choose from to help build your goals:
  1. Current Forecast: Set forecasted numbers as your goals.
  2. Last Year (LY) Performance + X%: Add a percentage offset to last year's actual performance.
  3. RE Pro Estimate + X%: Choose revenue estimates with an optional percentage offset.
  4. Market Dashboard Compset + X%: Choose any market dashboard compset average performance, plus an optional offset.
  5. Average of all sources: Choose an option that calculates the average of all available sources.

3. If you already know your targets and do not need these data sources, you can bypass them and manually edit your row of listings just like an Excel spreadsheet.
4. Once your monthly values are entered, click the red Tick (Done) CTA to temporarily save the row.
5. To apply the updates to your account, click Save Changes or Save & Close at the bottom of the panel to permanently save your goals.
![image](https://help.pricelabs.co/galleryDocuments/edbsnf4af43529d2bc194d179391851f27680df07d6860d5f82034b3cf2f051d2ee3ead7b9832e4545ad7c2ce2b65cd0168d7?inline=true)

### Method 2: Bulk Updating Goals
You can also use the bulk update functionality to quickly apply the same manual targets or smart data sources across multiple listings, groups, or accounts at once.
1. Select your items: Simply check the boxes next to all the listings (or groups/accounts) you want to update.
![image](https://help.pricelabs.co/galleryDocuments/edbsn340d1580469448ff6d925a90b440f8bc0c162325d85d8fec4d9fa2857ab1a41fa640b35390d1c51b526c58de192abdcc?inline=true)
2. Apply a goal or source: Type in a fixed manual goal for all months, or select one of the data sources (and add an optional offset) to apply it to your selection.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1366c144b6536eee800cd46bc72e4e3305c6cf42bb075540ea9e0e5f80a679167922d902c87e29a42ee159fb9bbbb25a?inline=true)
3. How it works: If you select multiple listings and choose a data source like Last Year Performance + 10%, each selected listing will automatically have its goals calculated and set based on its own individual last year performance plus the 10% offset. This allows you to scale your goal-setting logic across your entire portfolio in just a few clicks.

### Method 3: Bulk CSV Upload
If you prefer managing your numbers offline or in bulk, you can use the CSV upload option:
1. Click the Download CSV option to get a template prepopulated with the names of all your listings.
2. Fill out the template with your monthly goals.
3. Use the Upload CSV button to import your data back into PriceLabs.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1366c144b6536eee800cd46bc72e4e33c23bce19fb71190504600834b804ac8edd900bc062c0f75920df51169a0d786a?inline=true)

## Metrics, Levels, and Currency
You have the flexibility to define goals across various metrics and structural levels:
1. Available Metrics: You can set goals for 5 specific metrics: Rental Revenue, Total Revenue, Occupancy, ADR, and RevPAR. The setup process is the same for all of them.
2. Available Levels: Goals can be set at the Listing, Group, or Account level using the same workflow.
3. Currency Logic: For Listing level goals, targets will be set in the listing's native currency. For Group and Account levels, the mode (most common) of the currencies among the included listings is used for the goal currency.

## How Goals Are Applied in PriceLabs
Once your goals are saved, they automatically feed into your reporting dashboards to help you track performance:
1. Report Builder (RB): Goal application corresponds to the selected aggregation level. For example, a Group goal is used for Group-level rows, and a Listing goal is used for Listing-level rows. By default, Group and Account metrics will be the aggregate of the listings within them, unless custom group/account goals have been explicitly set.
2. Owner Reports: The Listing Level goal will always be used.
3. Pricing Dashboard & Multi Calendar (PD & MC): The Listing Level goal will always be used.
