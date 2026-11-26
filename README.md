# Retail Pricing & Discount Analysis

> Portfolio project. **All sales data is synthetic** and uses generic brands (Brand A-E). It recreates the retail/FMCG sales, pricing and discount analysis I delivered at a consumer-insights company, without any client data.

## Business problem
Retail and brand teams run frequent discounts but rarely check whether the extra volume covers the price cut. They need to see revenue, gross margin and discount depth by category, and how each discount level affects margin.

## What I built
- **Data:** `data/products.csv` (20 SKUs across Baby Care, Skincare, Snacks, Beverages with MRP and unit cost) and `data/weekly_sales.csv` (26 weeks x 3 stores, discount % and units sold).
- **Excel analysis:** `Retail_Pricing_Discount_Analysis.xlsx`
  - *Weekly Sales* - selling price, revenue, COGS and gross margin calculated per row.
  - *Category Summary* - units, revenue, gross margin %, weighted average discount and revenue share, with chart.
  - *Discount Band Analysis* - compares no discount vs 1-10%, 11-20%, 21-30% on units, margin % and margin per SKU-week.
  - *Competitor Price Check* - template that flags each SKU as above, below or in line with market.
- **Python:** `scripts/analysis.py` reproduces the category and discount-band tables.

## Skills shown
Pricing and promotion analysis, gross margin modelling, SUMPRODUCT weighted averages, INDEX/MATCH, pandas, business recommendations.
