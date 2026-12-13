---
title: Links, Causes and Honest Conclusions
summary: Measure how strongly two numbers are linked, and avoid the traps that make true data mislead.
quiz:
  - q: Ice cream sales and drowning accidents rise together. What is the best explanation?
    options: ["Ice cream causes drowning", "Hot weather increases both", "Drowning causes ice cream sales"]
    answer: 1
    why: A third thing (the weather) drives both. A link does not prove a cause.
  - q: What does a correlation close to 0 mean?
    options: ["There is no straight-line link between the two numbers", "The data is wrong", "The link is very strong"]
    answer: 0
    why: Values near 1 or -1 are strong links. Values near 0 show little or no straight-line link.
  - q: Why can a bar chart that starts at 90 mislead people?
    options: ["It uses too much ink", "Charts must start at 100", "A small difference looks enormous"]
    answer: 2
    why: People compare the length of the bars, so the bars must start at zero.
---

## Measure a link

**Correlation** is a number from −1 to 1 that shows how closely two columns move together in a straight line.

| Correlation | Meaning |
|---|---|
| near 1 | when one goes up, so does the other |
| near 0 | no straight-line link |
| near −1 | when one goes up, the other goes down |

```py data
import pandas as pd

study = pd.read_csv("study.csv")
print(study[["hours", "absences", "score"]].corr().round(2))
```

Hours and score are strongly linked. Absences and score are strongly linked the other way. (These 12 students are invented, and real data is rarely this neat.)

## A link is not a cause

It is tempting to say "studying one more hour **causes** a higher score". This data cannot prove that. Other explanations are possible:

- students who enjoy the subject may both study more **and** score higher
- students who are ill may miss class, study less **and** score lower
- it may be luck, because 12 students is a very small group

To show a cause you usually need a fair experiment, or a lot more evidence.

**Remember:** Write "students who studied more **also** scored higher", not "studying more **made** them score higher".

## When the whole picture hides the parts

Which hospital is better? Here is some invented data:

```py data
import pandas as pd

df = pd.DataFrame({
    "hospital": ["North", "North", "South", "South"],
    "case": ["easy", "serious", "easy", "serious"],
    "patients": [100, 900, 900, 100],
    "recovered": [98, 630, 855, 60],
})
overall = df.groupby("hospital")[["patients", "recovered"]].sum()
print((overall["recovered"] / overall["patients"] * 100).round(1))
print()
df["rate"] = (df["recovered"] / df["patients"] * 100).round(1)
print(df.pivot(index="case", columns="hospital", values="rate"))
```

Overall, South looks much better. But look inside the groups: North does better with easy cases **and** with serious ones. North only looks worse because it treats far more serious cases.

This is called **Simpson's paradox**. Before you share a comparison, ask whether the groups are really alike.

## The same numbers, two charts

```py data
import matplotlib.pyplot as plt

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.6))
for ax in (a, b):
    ax.bar(["Class A", "Class B"], [92, 95], color="#0f7f82")
    ax.set_ylabel("Average score")
a.set_ylim(90, 96)
a.set_title("Misleading: starts at 90")
b.set_ylim(0, 100)
b.set_title("Honest: starts at 0")
fig.tight_layout()
plt.show()
```

Both charts use the same two numbers. On the left, Class B looks more than twice as good. On the right, you can see that the classes are nearly equal.

## Before you share

Ask yourself:

1. How many rows is this based on?
2. What did I leave out, and did I say so?
3. Could something else explain it?
4. Am I claiming a cause when I only have a link?
5. Would I say the same if the answer were one I did not like?

## Practice

Find a chart in the news or on social media. Where does its axis start? Does it say how many people were counted?
