---
title: Numbers and Operators
summary: Do maths with arithmetic operators, compare values, and combine conditions with and, or and not.
quiz:
  - q: What is `17 // 5`?
    options: ["3.4", "3", "2"]
    answer: 1
    why: // is floor division. It gives the whole-number part of the result.
  - q: What is `17 % 5`?
    options: ["2", "3", "3.4"]
    answer: 0
    why: "% gives the remainder: 17 = 5 x 3 + 2."
  - q: What does `5 > 3 and 2 > 4` give?
    options: ["True", "False"]
    answer: 1
    why: and needs both sides to be True. 2 > 4 is False.
---

## Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 3` | `10` |
| `-` | subtract | `7 - 3` | `4` |
| `*` | multiply | `7 * 3` | `21` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | floor divide | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `2 ** 3` | `8` |

```py run
price = 1200
quantity = 3
print("Total:", price * quantity)
print("Each of 4 friends pays:", price * quantity / 4)
print("Whole boxes of 12:", 50 // 12, "with", 50 % 12, "left over")
print("2 to the power 10:", 2 ** 10)
```

Notice that `/` always gives a **float** (`900.0`), even when the answer is a whole number.

## Rounding

```py run
average = 67.456
print(round(average))      # nearest whole number
print(round(average, 1))   # one decimal place
print(f"{average:.2f}")    # format with exactly 2 decimals (more on this in Strings)
```

## Comparison operators

Comparisons give back `True` or `False`.

```py run
score = 68
print(score > 50)
print(score >= 70)
print(score == 68)   # equal to (two equals signs)
print(score != 68)   # not equal to
```

**Remember:** One `=` stores a value. Two `==` compares values.

Python lets you chain comparisons, just like in maths:

```py run
score = 68
print(60 <= score < 70)   # is the score in the 60s?
```

## Logical operators: `and`, `or`, `not`

Python uses plain English words:

```py run
age = 17
has_consent = True

print("Can join:", age >= 18 or has_consent)
print("Adult with consent:", age >= 18 and has_consent)
print("No consent:", not has_consent)
```

## Useful built-in maths functions

```py run
scores = [45, 72, 88, 61]
print(max(scores))
print(min(scores))
print(sum(scores))
print(sum(scores) / len(scores))
print(abs(-15))
```

## Practice

A student scored 45, 72 and 88 in three tests. Print the total, the average rounded to one decimal place, and whether the average is at least 60.
