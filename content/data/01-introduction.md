---
title: Introduction to Data Analysis
summary: What data analysis is, the five steps every analyst follows, and your first answer from real rows of data.
quiz:
  - q: What is the first step of a good analysis?
    options: ["Draw a chart", "Ask a clear question", "Delete the empty rows"]
    answer: 1
    why: Without a clear question you cannot know which data, sums or charts you need.
  - q: What is pandas?
    options: ["A Python library for working with tables of data", "A type of chart", "A spreadsheet program"]
    answer: 0
    why: pandas gives Python tables, with tools to clean, filter and summarise them.
  - q: In a table of shop orders, what does one row usually stand for?
    options: ["One column", "One whole month", "One order"]
    answer: 2
    why: Each row is one record (here, one order) and each column is one fact about it.
---

**Data analysis** means turning rows of raw facts into answers that help someone decide what to do. Which product sells best? Which month was slow? Do students who study more score higher?

Shops, hospitals, banks, schools and football clubs all need people who can answer questions like these.

## The five steps

| Step | What you do | Example |
|---|---|---|
| 1. Ask | Write a clear question | Which city brings in the most money? |
| 2. Collect | Get the data | Download the shop's orders |
| 3. Clean | Fix mistakes and gaps | Change "lagos " to "Lagos" |
| 4. Analyse | Count, group and compare | Add up the sales for each city |
| 5. Share | Explain it simply | One chart and two sentences |

Beginners often jump straight to step 4. Good analysts spend plenty of time on steps 1 and 3.

## What you need to know first

You should know basic Python: variables, lists, dictionaries and functions. If you don't yet, take our [Python course](../py/index.html) first, then come back.

We will use three popular tools:

- **pandas** for tables of data
- **matplotlib** for charts
- **CSV files**, the simplest way to store a table

## Meet the data

Most lessons use `shop_sales.csv`, the orders of a small school-supplies shop from January to June 2026. Prices are in naira. **The shop is invented**, so you can practise safely.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales[["order_id", "date", "city", "product", "quantity"]].head())
```

Each **row** is one order. Each **column** is one fact about that order.

**Note:** The first time you press **Try it yourself** in this course, your browser downloads Python and the data tools. That can take a minute. After that it is quick.

## Your first answer

How many orders are there, and how many came from each city?

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print("Orders:", len(sales))
print(sales["city"].value_counts())
```

Two lines of work, and you already know where the customers are. Doing that by hand would mean counting hundreds of rows.

## Working on your own computer

You can do this whole course in the browser. To work on your own computer, install the tools:

```bash
pip install pandas matplotlib
```

Then download the practice files into the same folder as your code: [shop_sales.csv](../data/shop_sales.csv), [products.csv](../data/products.csv), [messy_orders.csv](../data/messy_orders.csv) and [study.csv](../data/study.csv).

## Practice

Open the last example and change `"city"` to `"payment"`. Which way of paying do customers use most?
