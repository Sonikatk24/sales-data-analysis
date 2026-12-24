# Sales Data Analysis

> Exploratory analysis of order data with pandas: trends, categories, regions and the effect of discounts.

## About

Loads a sales CSV, computes KPIs, monthly revenue with month-over-month growth, category and region breakdowns, and how discounts relate to units sold. A four-panel dashboard image is saved. The included dataset is generated with a fixed seed; swap in real data with the same columns.

## Features

- KPI summary and monthly growth table
- Category and region breakdowns
- Discount vs units-per-order analysis
- Dashboard chart saved as PNG
- Reproducible data generator and tests

## Tech stack

Python 3, pandas, NumPy, matplotlib

## Project structure

```text
sales-data-analysis/
├── generate_data.py     # synthetic data -> data/sales.csv
├── analysis.py          # analysis + dashboard
├── data/sales.csv
├── tests/test_analysis.py
└── results/
    ├── results.txt
    └── dashboard.png
```

## How to run

```bash
pip install -r requirements.txt
python generate_data.py     # optional: regenerate the dataset
python analysis.py
```
Required CSV columns: `order_date, region, category, unit_price, discount, units, revenue`.

## Results

Output of `python analysis.py` on the **synthetic** dataset (3,000 orders, Jan-Nov 2026).

**Program output**

![Program output - screenshot](results/output-screenshot.png)

<details>
<summary>Text version of the output</summary>

```text
Orders: 3000   Units: 7283   Revenue: Rs. 16,054,804   Avg order value: Rs. 5,352

== Monthly revenue (Rs.) ==
               revenue  mom_growth_%
order_date                          
2026-01    1,280,184.3           NaN
2026-02    1,133,381.4         -11.5
2026-03    1,162,980.9           2.6
2026-04    1,476,319.7          26.9
2026-05    1,033,219.6         -30.0
2026-06    1,127,241.2           9.1
2026-07    1,473,111.5          30.7
2026-08    1,123,304.5         -23.7
2026-09    1,403,711.9          25.0
2026-10    2,424,447.0          72.7
2026-11    2,416,901.8          -0.3

== By category ==
               revenue  orders  avg_order
category                                 
Electronics 10,900,473     593     18,382
Home         2,243,568     415      5,406
Clothing     1,973,541     751      2,628
Groceries      615,900     925        666
Books          321,322     316      1,017

== By region ==
           revenue  share_%
region                     
South  5,764,487.3     35.9
North  4,212,371.5     26.2
West   3,429,994.7     21.4
East   2,647,950.4     16.5

== Discount vs units per order ==
          orders  avg_units  avg_revenue
discount                                
0.00        1157       2.01     4,519.21
0.05         567       2.38     5,057.72
0.10         641       2.63     6,002.43
0.15         321       2.78     5,638.82
0.20         314       3.28     7,327.16

Best month: 2026-10 (Rs. 2,424,447); weakest month: 2026-05 (Rs. 1,033,220)
Top category: Electronics (67.9% of revenue)
Top region: South (35.9% of revenue)
Correlation (discount vs units per order): 0.32
```

</details>

![Dashboard](results/dashboard.png)

### What the results show

- The data was generated with a festive-season boost in October and November, and the analysis recovers that pattern.
- Discounted orders contain more units on average, but higher discounts also reduce revenue per unit, so this view alone does not show whether discounts are profitable.

## Tests

```bash
python -m unittest discover -s tests
```

## Notes and limitations

- All business figures come from generated data. They demonstrate the analysis method and are not real sales.

## Possible improvements

- Profit margin analysis
- Customer segmentation
- Interactive dashboard with Streamlit

## Author

Sonika T K - [@Sonikatk24](https://github.com/Sonikatk24)

## License

MIT License. See [LICENSE](LICENSE).
