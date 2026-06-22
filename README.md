# Global Superstore — Sales & Profit Performance Dashboard

A Python-built executive dashboard analysing **four years of global retail data** — 51,290 orders across 147 countries, 2011–2014.

![Dashboard](dashboard.png)

> Built as **Week 4** of my weekly data-science portfolio. German labels and German number formatting throughout, designed for a DACH recruiter audience.

## The questions this dashboard answers

1. **Is the business growing?** Yes — sales nearly doubled 2011→2014 (+90% over 4 years). But margin stayed flat at 11.6%.
2. **Where is profit actually coming from?** Consumer segment drives over half of profit. Technology category has the best margin (14%); Furniture the worst (6.9%).
3. **What's bleeding profit?** *Tables* — the single sub-category that loses money (-$64k on $757k sales). 16 of 17 sub-categories are profitable.
4. **Are discounts working?** No. Every discount band above 20% loses money. The data argues for a 20% discount ceiling.

## Headline numbers

| | |
|---|---|
| Total Sales | **$12.64M** |
| Total Profit | **$1.47M** |
| Profit Margin | **11.6%** |
| Orders | **25,035** |
| Customers | **1,590** |
| Countries | **147** |
| Markets | 7 (APAC, EU, US, LATAM, EMEA, Africa, Canada) |
| Window | March 2011 – Dec 2014 |

## The data

- **Source:** [Global Superstore (Kaggle / Tableau sample)](https://www.kaggle.com/datasets/apoorvaappz/global-super-store-dataset)
- **Grain:** one row per order line (51,290 rows, 24 columns)
- **Key fields:** Order Date, Market, Country, Category, Sub-Category, Segment, Sales, Profit, Discount, Quantity, Shipping Cost
- A trimmed 14-column version (`superstore_clean.csv`) is included for reproducibility.

## What's in this repo

| File | Purpose |
|---|---|
| `dashboard.png` | The final dashboard (1600×900, German labels) |
| `build_dashboard.py` | Python script that generates the dashboard from the CSV |
| `superstore_clean.csv` | Cleaned dataset (ISO dates, UTF-8) |
| `requirements.txt` | Python dependencies |
| `README.md` | This file |

## Run it yourself

```bash
pip install -r requirements.txt
python build_dashboard.py
```

A fresh `dashboard.png` is written next to the script.

## Tools

**Python** · pandas · numpy · matplotlib

## Design notes

- Six visuals — KPI strip + 5 charts — chosen to answer the four questions above
- German number formatting (`1.234,56`) and German subtitles throughout
- Colour-coded profit visuals (green = profitable, red = loss-making) for instant readability
- Cohesive navy / teal / gold palette; recruiter-friendly typography

---

**Author:** Pavethran Muthukumaran · [LinkedIn](https://www.linkedin.com/in/pavethran-m/)
*Week 4 of my weekly data-science portfolio.*
