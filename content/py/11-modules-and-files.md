---
title: Modules and Files
summary: Use Python's built-in modules, install packages with pip, and read and write files.
quiz:
  - q: How do you use the math module in your code?
    options: ["include math", "import math", "require(\"math\")"]
    answer: 1
    why: import loads a module so you can use its functions.
  - q: Why is `with open(...) as f:` the recommended way to open files?
    options: ["It is faster", "It closes the file automatically, even if an error happens", "It is the only way"]
    answer: 1
    why: The with block always closes the file when it ends.
  - q: Which tool installs extra packages like pandas?
    options: ["pip", "npm", "git"]
    answer: 0
    why: pip installs Python packages from PyPI.
---

## Importing modules

A **module** is a file of ready-made code. Python comes with hundreds of them, the "standard library".

```py run
import math

print(math.sqrt(144))
print(math.pi)
print(math.ceil(4.2), math.floor(4.8))
```

You can import just the parts you need:

```py run
from datetime import date

exam_day = date(2027, 5, 10)
today = date(2026, 12, 4)
print((exam_day - today).days, "days until the exam")
```

## A few useful built-in modules

```py run
import random
import statistics

random.seed(1)                       # makes the "random" results repeatable
print(random.randint(1, 6))          # roll a dice
print(random.choice(["Ada", "Bayo", "Chika"]))

scores = [45, 72, 88, 61, 72]
print(statistics.mean(scores))
print(statistics.median(scores))
print(statistics.mode(scores))
```

## Installing packages with pip

Thousands more packages live on **PyPI** (the Python Package Index). Install them from a terminal:

```bash
pip install pandas
```

Then import them like any module. `pandas` for spreadsheets and data, `requests` for the web, and `matplotlib` for charts are three of the most popular.

## Writing a file

```py run
with open("scores.txt", "w") as f:
    f.write("Ada,82\n")
    f.write("Bayo,47\n")
    f.write("Chika,91\n")

print("Saved!")
```

`"w"` means write (it replaces the file if it exists). Use `"a"` to add to the end instead.

## Reading a file

```py run
with open("scores.txt", "w") as f:
    f.write("Ada,82\nBayo,47\nChika,91\n")

with open("scores.txt") as f:
    for line in f:
        name, score = line.strip().split(",")
        print(f"{name} scored {score}")
```

**Tip:** Always use `with open(...)`. It closes the file automatically when the block ends, even if an error happens inside it.

## CSV files

Spreadsheets are often saved as CSV (comma-separated values). The `csv` module reads them properly, including tricky cases like commas inside quotes:

```py run
import csv

with open("class.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "score"])
    writer.writerows([["Ada", 82], ["Bayo", 47], ["Chika", 91]])

with open("class.csv") as f:
    rows = list(csv.DictReader(f))

print(rows[0])
print("Average:", sum(int(r["score"]) for r in rows) / len(rows))
```

## Practice

Write a list of five students and scores to `results.csv`, then read it back and print only the students who scored 60 or more.
