# Power BI Dashboard — Setup Guide

## Overview
This guide walks you through building the interactive Power BI dashboard
for the E-Commerce Sales Performance project.

---

## Step 1: Load the Dataset

1. Open **Power BI Desktop**
2. Click **Home → Get Data → Text/CSV**
3. Select `data/ecommerce_sales.csv`
4. Click **Transform Data** to open Power Query Editor

---

## Step 2: Data Transformations in Power Query

Apply the following transformations:

| Column | Action |
|--------|--------|
| `order_date` | Change type → **Date** |
| `unit_price`, `revenue`, `discount_amt` | Change type → **Decimal Number** |
| `quantity`, `discount_pct` | Change type → **Whole Number** |
| All text columns | Change type → **Text** |

**Add these custom columns:**

```powerquery
-- Year
= Date.Year([order_date])

-- Month Number
= Date.Month([order_date])

-- Month Name
= Date.ToText([order_date], "MMM")

-- Quarter
= "Q" & Text.From(Date.QuarterOfYear([order_date])) & " " & Text.From(Date.Year([order_date]))
```

Click **Close & Apply**.

---

## Step 3: Create a Date Table (Best Practice)

In the **Modeling** tab → **New Table**:

```dax
DateTable = 
CALENDAR(DATE(2023,1,1), DATE(2024,12,31))
```

Then add columns:
```dax
Year       = YEAR(DateTable[Date])
Month No   = MONTH(DateTable[Date])
Month Name = FORMAT(DateTable[Date], "MMM")
Quarter    = "Q" & FORMAT(DateTable[Date], "Q YYYY")
```

Mark as **Date Table** and create relationship:
`DateTable[Date]` → `ecommerce_sales[order_date]`

---

## Step 4: DAX Measures

Create a **Measures Table** (New Table → `_Measures = {""}`), then add:

```dax
-- Total Revenue (Delivered only)
Total Revenue = 
CALCULATE(SUM(ecommerce_sales[revenue]),
          ecommerce_sales[order_status] = "Delivered")

-- Total Orders
Total Orders = COUNTROWS(ecommerce_sales)

-- Delivered Orders
Delivered Orders = 
CALCULATE(COUNTROWS(ecommerce_sales),
          ecommerce_sales[order_status] = "Delivered")

-- Avg Order Value
Avg Order Value = 
CALCULATE(AVERAGE(ecommerce_sales[revenue]),
          ecommerce_sales[order_status] = "Delivered")

-- Return Rate %
Return Rate % = 
DIVIDE(
    CALCULATE(COUNTROWS(ecommerce_sales), ecommerce_sales[order_status] = "Returned"),
    [Total Orders], 0) * 100

-- Cancellation Rate %
Cancel Rate % = 
DIVIDE(
    CALCULATE(COUNTROWS(ecommerce_sales), ecommerce_sales[order_status] = "Cancelled"),
    [Total Orders], 0) * 100

-- Total Units Sold
Total Units = 
CALCULATE(SUM(ecommerce_sales[quantity]),
          ecommerce_sales[order_status] = "Delivered")

-- YoY Revenue Growth %
Revenue Growth YoY % = 
VAR CurrentYear = CALCULATE([Total Revenue], YEAR(ecommerce_sales[order_date]) = 2024)
VAR PrevYear    = CALCULATE([Total Revenue], YEAR(ecommerce_sales[order_date]) = 2023)
RETURN DIVIDE(CurrentYear - PrevYear, PrevYear, 0) * 100
```

---

## Step 5: Dashboard Pages & Visuals

### Page 1 — Executive Summary
| Visual | Fields |
|--------|--------|
| Card (4x) | Total Revenue, Total Orders, Avg Order Value, Return Rate % |
| Donut Chart | Revenue by Category |
| Bar Chart | Revenue by Region |
| Line Chart | Monthly Revenue Trend (2023 vs 2024) |

### Page 2 — Product Performance
| Visual | Fields |
|--------|--------|
| Bar Chart (horizontal) | Top 10 Products by Revenue |
| Matrix Table | Category × Region Revenue |
| Stacked Bar | Units Sold by Category |
| Treemap | Product Revenue Share |

### Page 3 — Order & Customer Insights
| Visual | Fields |
|--------|--------|
| Donut Chart | Order Status Distribution |
| Bar Chart | Revenue by Payment Method |
| Column Chart | Quarterly Revenue (2023 vs 2024) |
| Scatter Plot | Discount % vs Avg Revenue |

---

## Step 6: Slicers (Filters)

Add these slicers to all pages:
- **Year** (2023 / 2024)
- **Category** (multi-select)
- **Region** (multi-select)
- **Order Status**

Use **Sync Slicers** (View → Sync Slicers) to link across pages.

---

## Step 7: Formatting Tips

- Theme: Use **Executive** or custom theme with `#1F4E79` as primary color
- Enable **Cross-filtering** between visuals
- Add **Tooltips** showing Revenue + Order Count on hover
- Use **Conditional Formatting** on tables (data bars for revenue column)
- Set **Page Navigation** buttons for easy page switching

---

## Step 8: Export & Publish

- Save as `powerbi/ecommerce_dashboard.pbix`
- Publish to **Power BI Service** (optional)
- Export PDF: File → Export → PDF

---

## Dashboard Preview

Refer to `assets/` folder for chart screenshots generated from Python analysis.
These mirror the exact KPIs and visuals replicated in Power BI.
