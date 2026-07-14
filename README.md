# Task 10: Interactive Business Dashboard in Streamlit

**Intern:** Huzaifa Himad
**Intern ID:** DHC 2724
**Organization:** DevelopersHub Corporation — Data Science & Analytics Internship (Advanced Task Set)

## Task Objective
Develop an interactive dashboard for analyzing sales, profit, and segment-wise
performance.

## Dataset
Global Superstore Dataset — 51,290 rows, 24 columns (orders, sales, profit,
region, category, sub-category, customer, and shipping data).

## Approach
1. Cleaned and loaded the dataset (parsed `Order Date`; only `Postal Code` has
   nulls, expected for non-US markets and not needed for the KPIs used here).
2. Built an **interactive Streamlit dashboard** (`app.py`) with sidebar filters
   for **Region, Category, and Sub-Category**.
3. Displayed live KPIs: Total Sales, Total Profit, Order Count, Profit Margin.
4. Built interactive charts (Plotly): sales trend over time, profit by category,
   sales by sub-category, top 5 customers by sales, and a regional performance
   table.
5. Additionally provided a **static companion analysis notebook**
   (`Task10_Business_Dashboard_Analysis.ipynb`) running the same logic and
   producing the same figures as executed, non-interactive outputs — useful for
   grading/review without needing to launch a live server.

## Results — Overall KPIs
- **Total Sales:** $12,642,502
- **Total Profit:** $1,467,457
- **Total Orders:** 25,035
- **Profit Margin:** 11.61%

**Profit by category:** Technology ($663.8K) > Office Supplies ($518.5K) >
Furniture ($285.2K) — Furniture has the thinnest margin of the three despite
meaningful sales volume, worth flagging to the business.

## Skills Demonstrated
- Business Intelligence (BI) dashboarding
- Data storytelling
- User interactivity with Streamlit (filters, live KPIs)
- Visual KPI analysis (Plotly)

## Files
- `app.py` — live interactive Streamlit dashboard
- `Task10_Business_Dashboard_Analysis.ipynb` — executed static companion notebook
- `Global_Superstore2.csv` — dataset
- `sales_over_time.png`, `profit_by_category.png`, `sales_by_subcategory.png`,
  `top5_customers.png`, `regional_sales.png`

## How to Run

**Interactive dashboard:**
```bash
pip install streamlit pandas plotly
streamlit run app.py
```

**Static analysis notebook:**
```bash
pip install pandas numpy matplotlib seaborn
jupyter nbconvert --to notebook --execute Task10_Business_Dashboard_Analysis.ipynb
```
