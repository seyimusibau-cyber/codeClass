---
title: Charts with Matplotlib
summary: Choose the right chart, draw it in a few lines, and label it so anyone can read it.
quiz:
  - q: Which chart is best for showing a change over time?
    options: ["A pie chart", "A line chart", "A histogram"]
    answer: 1
    why: A line leads the eye from one moment to the next.
  - q: What does a histogram show?
    options: ["How values are spread out", "Which city is first", "The link between two columns"]
    answer: 0
    why: It counts how many values fall into each range.
  - q: What must every chart have?
    options: ["Bright colours", "A 3D effect", "A title and labels that include the units"]
    answer: 2
    why: A reader should understand the chart without asking you what it means.
---

A good chart lets someone see the answer in five seconds. Choose the type from your question:

| Your question | Chart |
|---|---|
| Which is biggest? | Bar chart |
| How does it change over time? | Line chart |
| How are the values spread out? | Histogram |
| Are two numbers linked? | Scatter plot |

## Bar chart: compare groups

```py data
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
by_product = sales.groupby("product")["total"].sum().sort_values() / 1000

fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(by_product.index, by_product, color="#0f7f82")
ax.set_title("Backpacks bring in the most money")
ax.set_xlabel("Sales, January to June 2026 (₦ thousand)")
plt.show()
```

`barh` draws the bars sideways, so long names are easy to read. Sorting the bars makes the order clear.

Look at the title. "Sales by product" would only say what the chart is. **"Backpacks bring in the most money" tells the reader the answer.**

## Line chart: change over time

```py data
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]
monthly = sales.groupby(sales["date"].dt.month)["total"].sum() / 1000

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(["Jan", "Feb", "Mar", "Apr", "May", "Jun"], monthly, marker="o", color="#0f7f82")
ax.set_ylim(bottom=0)
ax.set_title("Sales are highest in January")
ax.set_ylabel("Sales (₦ thousand)")
plt.show()
```

## Histogram: how values are spread out

```py data
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("shop_sales.csv")
total = sales["quantity"] * sales["unit_price"] / 1000

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(total, bins=range(0, 31, 2), color="#0f7f82", edgecolor="white")
ax.set_title("Most orders are under ₦12,000")
ax.set_xlabel("Order total (₦ thousand)")
ax.set_ylabel("Number of orders")
plt.show()
```

Each bar covers ₦2,000. Try changing the `2` in `range(0, 31, 2)` to `5` and see how the shape changes.

## Scatter plot: are two numbers linked?

```py data
import pandas as pd
import matplotlib.pyplot as plt

study = pd.read_csv("study.csv")

fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(study["hours"], study["score"], color="#0f7f82")
ax.set_title("Students who studied longer scored higher")
ax.set_xlabel("Hours of study in the week")
ax.set_ylabel("Test score")
plt.show()
```

Each dot is one student. The dots climb from left to right, so the two numbers rise together. The next lesson looks at what that does and does **not** prove.

## Four habits for clear charts

1. Put the answer in the title.
2. Label the axes, with units such as ₦ or hours.
3. Start bar charts at zero.
4. Use one colour, unless the colours mean something.

**Tip:** On your own computer, save a chart with `plt.savefig("sales.png", dpi=150)`, just before `plt.show()`.

## Practice

Draw a bar chart of the number of orders for each payment type. Write a title that gives the answer.
