# 🛒 E-Commerce Sales Performance Dashboard

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)
![SQL](https://img.shields.io/badge/SQL-MySQL%20%7C%20PostgreSQL-4479A1?logo=mysql)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

A complete end-to-end Data Analytics project analyzing **5,000 e-commerce orders** across 2023–2024. The project covers data generation, cleaning, exploratory data analysis (EDA) using Python, SQL querying, and an interactive Power BI dashboard.

---

## 📌 Project Objective

Analyze sales data from a simulated Indian e-commerce platform to:
- Identify **top-performing categories, products, and regions**
- Track **monthly and quarterly revenue trends** (2023 vs 2024)
- Understand **customer order behaviour** and payment preferences
- Evaluate the **impact of discounts** on revenue
- Build an **interactive Power BI dashboard** for business stakeholders

---

## 🗂️ Project Structure

```
ecommerce-dashboard/
│
├── data/
│   └── ecommerce_sales.csv          # Dataset (5,000 orders)
│
├── scripts/
│   ├── generate_data.py             # Synthetic dataset generation
│   ├── eda_analysis.py              # Full EDA + chart generation
│   └── sql_queries.sql              # 12 business SQL queries
│
├── notebooks/
│   └── EDA_Notebook.ipynb           # Jupyter Notebook (step-by-step)
│
├── powerbi/
│   └── POWERBI_GUIDE.md             # Power BI setup & DAX measures guide
│
├── assets/
│   ├── 01_revenue_by_category.png
│   ├── 02_monthly_revenue_trend.png
│   ├── 03_regional_performance.png
│   ├── 04_top10_products.png
│   ├── 05_order_status.png
│   ├── 06_payment_method.png
│   ├── 07_heatmap_category_region.png
│   ├── 08_quarterly_revenue.png
│   └── 09_discount_impact.png
│
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

**File:** `data/ecommerce_sales.csv`  
**Rows:** 5,000 orders | **Period:** Jan 2023 – Dec 2024

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | String | Unique order identifier |
| `customer_id` | String | Customer identifier |
| `order_date` | Date | Date the order was placed |
| `category` | String | Product category (5 categories) |
| `product` | String | Product name (25 products) |
| `region` | String | Delivery region (North/South/East/West/Central) |
| `quantity` | Integer | Units ordered |
| `unit_price` | Float | Price per unit (₹) |
| `discount_pct` | Integer | Discount percentage applied |
| `discount_amt` | Float | Total discount amount (₹) |
| `revenue` | Float | Final revenue after discount (₹) |
| `payment_method` | String | Payment mode used |
| `order_status` | String | Delivered / Returned / Cancelled / Pending |

---

## 📈 Key Findings

| KPI | Value |
|-----|-------|
| 💰 Total Revenue | ₹4,05,53,678 |
| 📦 Total Orders | 5,000 |
| ✅ Delivered Orders | 3,721 (74.4%) |
| 🛍️ Avg Order Value | ₹10,899 |
| 📉 Return Rate | 10.0% |
| ❌ Cancellation Rate | 8.5% |

### 🔍 Business Insights

1. **Electronics dominates** — 70.5% of total revenue driven by Laptops & Smartphones
2. **North & South regions** generate the highest revenue; Central region underperforms
3. **Q4 peak** — Both 2023 and 2024 show highest revenue in Q4 (festive season)
4. **UPI & Credit Card** are the preferred payment methods (combined ~55% of orders)
5. **20–25% discount** orders have higher average order value — customers buy more when discounted
6. **Books category** contributes only 1.1% of revenue — potential upsell opportunity

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ecommerce-dashboard.git
cd ecommerce-dashboard
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Analysis
```bash
# Generate charts and print KPIs
python scripts/eda_analysis.py
```

### 4. Open Jupyter Notebook
```bash
jupyter notebook notebooks/EDA_Notebook.ipynb
```

### 5. SQL Analysis
Import `data/ecommerce_sales.csv` into MySQL/PostgreSQL and run queries from `scripts/sql_queries.sql`.

### 6. Power BI Dashboard
Follow the step-by-step guide in `powerbi/POWERBI_GUIDE.md`.

---

## 📉 Charts Generated

| # | Chart | Description |
|---|-------|-------------|
| 1 | Revenue by Category | Bar + Pie chart |
| 2 | Monthly Revenue Trend | Line chart (2023 vs 2024) |
| 3 | Regional Performance | Horizontal bar + order count |
| 4 | Top 10 Products | Horizontal bar |
| 5 | Order Status Distribution | Bar chart |
| 6 | Payment Method Revenue | Bar chart |
| 7 | Category × Region Heatmap | Seaborn heatmap |
| 8 | Quarterly Revenue | Grouped bar chart |
| 9 | Discount Impact | Dual-axis bar + line |

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Data cleaning, EDA, visualization |
| Pandas | Data manipulation & aggregation |
| NumPy | Numerical operations |
| Matplotlib / Seaborn | Chart generation |
| SQL (MySQL) | Business queries & data validation |
| Power BI | Interactive dashboard |
| Jupyter Notebook | Step-by-step analysis documentation |
| Git & GitHub | Version control |

---

## 👨‍💻 Author

**Bhoomika M P**  
B.E Computer Science | Data Analytics (Datamites)  
📧 bhoomikamp21@gmail.com  
🔗 [LinkedIn](www.linkedin.com/in/bhoomika-m-p-63b3b7219) | [GitHub](https://github.com/bhoomikamp)

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
