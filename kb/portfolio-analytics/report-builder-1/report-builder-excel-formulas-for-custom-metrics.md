---
title: "Report Builder: Excel Formulas for Custom Metrics"
permalink: "report-builder-excel-formulas-for-custom-metrics"
article_id: "388498000400539460"
source: "https://help.pricelabs.co/portal/en/kb/articles/report-builder-excel-formulas-for-custom-metrics"
category: "portfolio-analytics/report-builder-1"
updated: "2026-02-03"
created: "2025-10-15"
---

# Report Builder: Excel Formulas for Custom Metrics

With the new Live Excel Formulas feature in Report Builder, you can now create custom columns and apply dynamic formulas directly inside your reports — no need to export to Excel or rebuild your metrics manually each week.

This update allows you to perform real-time calculations and build personalized KPIs such as Net Revenue, Outperformance Flags, or any other custom metric, all within Report Builder.

## Before You Start

1. This feature is available in Report Builder custom templates only.

2. All edits and formulas are auto-saved as soon as you make them.

## Benefits

Previously, you needed to export reports to Excel to calculate additional metrics — making analysis static and time-consuming. With Live Excel Formulas, you can now:

1. Build custom KPIs and derived metrics directly in Report Builder.

2. Keep your analysis live and continuously updated.

3. Eliminate manual work from maintaining Excel-based dashboards.

4. Stay fully within the PriceLabs ecosystem — no more exporting and rebuilding.

This improvement greatly enhances workflow efficiency and makes Report Builder a more flexible, all-in-one reporting solution.

## How to Use Live Formulas

1. Open Your Custom Template

  1. Navigate to **Report Builder**

  2.
You can either open an existing custom template or create a new one.
![image](https://help.pricelabs.co/galleryDocuments/edbsn853a79bcb5e27a7ceb1cfcd21eb0a8a92ce52bfa121e417b5d1fd413ac7f36a78fcd18fe280c429912cd66aa9c581c57?inline=true)

2. Add a New Column

  1. Click on the “Add Columns” button to insert a blank column in your report grid.

3. Rename the Column

  1. Double-click the column header to rename it to your preferred metric (e.g., Net Revenue, Outperformance Flag, Margin %).

4.  Enter a Formula

  1. In any cell of the new column, add your formula such as:

    1. G2 = A2 - F2 + C2 / 100

    2. G2 = IF(A2 > C2, "Outperforming", "Underperforming")

  2. Once you hit Enter, the formula automatically applies to all rows in that column:

**Note: **We recommend that you click on the metric fields manually for dynamic population. If a formula is entered manually (e.g., M3+N3), this constant value will be applied across the entire column due to a current limitation. But if you just choose the columns using arrows or mouse, the referenced column name is used.

### **Video Sample:
**
**​**&amp;lt;br&amp;gt;**
**
## How to Edit and Update

1. To modify a formula, simply edit any cell within that custom column — your update will automatically apply across all rows.

2. All changes are saved instantly.
