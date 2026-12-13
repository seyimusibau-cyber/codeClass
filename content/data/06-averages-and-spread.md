---
title: Averages and Spread
summary: Choose between the mean and the median, and describe how spread out your numbers are.
quiz:
  - q: Five friends earn 50, 55, 60, 65 and 1,000. Which number best describes a typical friend?
    options: ["The mean (246)", "The median (60)", "The maximum (1,000)"]
    answer: 1
    why: One very large value pulls the mean far away from everybody else. The median is the middle value.
  - q: What does a large standard deviation tell you?
    options: ["The values are spread far from the mean", "The data has mistakes", "The mean is large"]
    answer: 0
    why: Standard deviation measures how far values usually are from the mean.
  - q: What does the 75% row in `describe()` mean?
    options: ["75 values were counted", "The answer is 75% correct", "Three quarters of the values are at or below this number"]
    answer: 2
    why: It is the 75th percentile, also called the third quartile.
---

## Mean and median

The **mean** is what most people call the average: add everything up and divide by how many there are. The **median** is the middle value once the numbers are in order.

```py data
import pandas as pd

pay = pd.Series([50, 55, 60, 65, 1000])
print("Mean:  ", pay.mean())
print("Median:", pay.median())
```

Nobody in that list earns anything close to 246. One huge value pulled the mean up. The median, 60, describes a typical person much better.

**Tip:** Work out both. If they are far apart, a few very large or very small values are pulling the mean. Say so when you share your answer.

## Our shop's orders

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
total = sales["quantity"] * sales["unit_price"]
print(f"Mean order:   ₦{total.mean():,.0f}")
print(f"Median order: ₦{total.median():,.0f}")
```

The mean is a little higher than the median, because a small number of big orders pull it up.

## The most common value

For words, you cannot work out a mean. Use the **mode**, the value that appears most often:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales["product"].mode()[0])
```

## How spread out are the numbers?

Two classes can have the same average and be very different:

```py data
import pandas as pd

class_a = pd.Series([58, 60, 62, 60, 60])
class_b = pd.Series([20, 95, 60, 30, 95])
for name, marks in [("A", class_a), ("B", class_b)]:
    print(name, "mean:", marks.mean(), "range:", marks.max() - marks.min(),
          "std:", round(marks.std(), 1))
```

- The **range** is the largest value minus the smallest.
- The **standard deviation** (`std`) shows how far values usually are from the mean.

In class A everyone is doing about the same. In class B some students need help now, and the average hides it.

## Quartiles

Quartiles cut the sorted data into four equal parts:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
total = sales["quantity"] * sales["unit_price"]
print(total.quantile([0.25, 0.5, 0.75]))
```

Half of all orders are between the first number and the last one. That is a clear, honest way to describe a "normal" order.

## Find unusual values

A common rule calls a value unusual (an **outlier**) when it is more than 1.5 times the middle half's width away from that middle half:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
q1, q3 = sales["total"].quantile([0.25, 0.75])
limit = q3 + 1.5 * (q3 - q1)
unusual = sales[sales["total"] > limit]
print("Limit:", limit)
print(unusual["product"].value_counts())
```

Every unusual order is for the same product, the most expensive one, bought two at a time. They are not mistakes. That is why you should look at outliers before you think about removing them.

## Practice

Find the mean and median of `quantity` for exercise books only. Are they close together?
