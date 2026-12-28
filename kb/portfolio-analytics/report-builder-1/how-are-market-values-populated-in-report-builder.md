---
title: "How are Market Values Populated in Report Builder"
permalink: "how-are-market-values-populated-in-report-builder"
article_id: "388498000275417528"
source: "https://help.pricelabs.co/portal/en/kb/articles/how-are-market-values-populated-in-report-builder"
category: "portfolio-analytics/report-builder-1"
updated: "2026-09-17"
created: "2024-11-28"
---

# How are Market Values Populated in Report Builder

Understanding market performance is crucial for making informed revenue management decisions. In PriceLabs’ Report Builder, market values such as **Market Occupancy**, **Market ADR**, and **Market RevPAR**  and other market metrics provide valuable insights by comparing your listings to your competitive set. This article explains how these market values are populated and introduces a new feature that allows mapping Market Dashboards (MD) and Compsets to specific groups or cities.

## How Market Values Are Derived in Report Builder for a listing level report (Header row is 'Listings')

For Market Values in Report Builder, when a listing level report is being created, we use the selection you have done on Neighborhood Data tab as the 'market'. In Neighborhood Data tab, this could be one of the below: 

### **Default Nearby Listings Set (System-Defined)
**
By default, PriceLabs uses the **Nearby Listings Set** defined in the Neighborhood Data (ND) section. This is automatically populated with listings geographically close to your property. The system calculates market metrics like occupancy, ADR, and RevPAR based on the performance of these nearby listing.
![image](https://help.pricelabs.co/galleryDocuments/edbsn1e87fb0434e683b0c2f6b2702979ea10f146bdb466ab3be3647c85c257be137b4d92ee888675266af61e1adc382750fb?inline=true)
Please note that changing the bedroom count for 'Nearby Listings' does not change the market definition in Report Builder reports, we continue to use the default selection of BR count independent of the selection here.

### **Custom Market Dashboard Compset (User-Defined)
**
You can create and manage your own **Compsets** by navigating to Market Dashboards. When a Compset is defined for a listing in ND, the Report Builder uses this data as the source for market values. This flexibility ensures that your market insights are based on the most relevant competitive landscape for your property.
![image](https://help.pricelabs.co/galleryDocuments/edbsn8fda07af46b9bb068a5c04cf7d474458f279255a2876955edf54717361976620631ba9868af140ef3fcfeb9e9fad173c?inline=true)

## Market definition for Groups, Cities, and More

When creating aggregated reports in PriceLabs Report Builder (e.g., at Group, Subgroup, City, or Bedroom Count levels), you can define the "market" values in two ways:

1. **Aggregate of Listings' Markets** (Default): Market values are determined by averaging the market data of each individual listing in the selected category (e.g., Group or City).

2. **Manually Defined Market**: You can specify market values directly. To do this:

  1. Go to the "Define Source for Market Values" section on the Report Builder homepage.

  2. Select a specific category (Group, Subgroup, City, or Bedroom Count).

  3. Use this defined source (Market Dashboard Compset) for market data when generating your report.

![image](https://help.pricelabs.co/galleryDocuments/edbsn8fda07af46b9bb068a5c04cf7d4744581542d52bd93d5dba3deab2f714e293fe34013e4921a3864617d9f7b00fe5ce59?inline=true)

**For example**: 

- If a **Group** is mapped to a particular Compset, the market values in reports will automatically reflect the data from that Compset for all reports with Header row as Group.
- If no mapping exists, the system will default to aggregate of listings' market as the market and average market values to come up with final market values for the Group.

## Case Use Example

**Scenario**: You have created groups based on Bedroom Count (BR Count) and City:
-

Chicago 2BR

-

Chicago 3BR

-

Milwaukee 1BR

-

Milwaukee 4BR

You also created two MDs for Chicago and Milwaukee, with compsets:

-

2BRChicago, 3BRChicago

-

1BRMilwaukee, 4BRMilwaukee

Steps to Map Chicago 2BR Group to the Relevant Compset:

1. Navigate to Report Builder and select Define Source for Market Values.
2. From the left-hand menu, choose Group.
3. All groups in the account will appear, with the default Mapped Dataset displayed as Aggregate of Listings in the Group.
4. Use the dropdown to change the dataset for the Chicago 2BR group:
  1. Select Chicago-MD from the dropdown for the Market Dataset.
  2. Then, for the Market Dashboard Compset, select 2BRChicago.

5. Repeat this process for all other groups (e.g., Milwaukee 1BR, Milwaukee 4BR & Chicago 3BR).

**Outcome**:

Now, when creating a report with the header row as Group, metrics like Market Occupancy, Market ADR, and others will reflect data from the assigned MD compsets for each group.

**Airbnb Fee Structure Change **

As hosts move to host only fee (Sept 15, 2026), the actual nightly rates on Airbnb will have the Airbnb commission baked in. Since market data reflects real guest facing rates scraped from Airbnb, it'll naturally show this same ~15% increase. Since both your own rates and market data include the OTA fee the same way, the comparison stays accurate and apples to apples.
## Conclusion

The combination of default Nearby Listings Sets, user-defined Compsets, and the new mapping feature makes PriceLabs’ Report Builder a powerful tool for benchmarking against the market. By understanding how market values are populated, you can create reports that provide actionable insights and help optimize performance.

For questions or support, feel free to reach out to [support@pricelabs.co](mailto:support@pricelabs.co)!
