---
title: If, Elif and Else
summary: Make decisions with if, elif and else, combine conditions, and use match for many options.
quiz:
  - q: "In the grade example on this page, which grade does a score of 55 get?"
    options: ["A", "C", "F"]
    answer: 1
    why: 55 is not >= 70, but it is >= 50, so the elif branch runs.
  - q: What ends the condition line of an if statement in Python?
    options: ["A semicolon", "A colon", "Curly braces"]
    answer: 1
    why: The line ends with a colon, and the block below it is indented.
  - q: Which value counts as False in an if?
    options: ["\"hello\"", "[1, 2]", "0"]
    answer: 2
    why: 0, empty strings, empty lists and None all count as False.
---

## The `if` statement

```py run
score = 72

if score >= 50:
    print("You passed!")
```

The line ends with a **colon**, and the code that belongs to the `if` is **indented**.

## `else` and `elif`

`elif` is short for "else if". Python checks each condition from the top and runs the **first** one that is true.

```py run
score = 64

if score >= 75:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "F"

print(f"A score of {score} is grade {grade}")
```

**Watch out:** Order matters. If you checked `score >= 50` first, a score of 90 would get a C.

## Combining conditions

```py run
age = 17
has_consent = True

if age >= 18 or has_consent:
    print("You can join the coding club.")
else:
    print("Please bring a consent form.")
```

## One-line if: the conditional expression

```py run
balance = 1500
message = "Enough for data" if balance >= 2000 else "Top up first"
print(message)
```

## Truthy and falsy values

`if` works with any value. These count as **False**: `False`, `0`, `""` (empty string), `[]` (empty list), `None`. Everything else counts as True.

```py run
username = ""

if username:
    print(f"Welcome, {username}")
else:
    print("Please enter a username.")
```

## `match`: comparing one value to many options

Python 3.10 added `match`, a tidy way to compare one value against a list of options:

```py run
day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend: time for a coding project!")
    case "Friday":
        print("Almost the weekend.")
    case _:
        print("School day.")
```

`|` means "or", and `case _` catches everything else.

## Practice

Write a program that stores a temperature and prints "Hot" above 30, "Warm" from 20 to 30, and "Cool" below 20. Change the temperature to test every branch.
