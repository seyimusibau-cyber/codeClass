---
title: Functions
summary: Write reusable functions with parameters, default values and return values, and add type hints.
quiz:
  - q: Which keyword defines a function in Python?
    options: ["function", "def", "func"]
    answer: 1
    why: Functions start with def, then the name and brackets.
  - q: What does a function return if it has no return statement?
    options: ["0", "None", "An empty string"]
    answer: 1
    why: Without return, a function gives back None.
  - q: 'In `def greet(name, title="Mr")`, what is `title="Mr"`?'
    options: ["A default value used when no title is passed", "A required argument", "A type hint"]
    answer: 0
    why: Parameters with = have a default value and become optional.
---

A **function** is a named block of code that does one job. Write it once, then call it whenever you need it.

## Defining and calling a function

```py run
def greet(name):
    print(f"Welcome to CodeClass, {name}!")

greet("Femi")
greet("Zainab")
```

## Returning a value

`return` sends a result back to the code that called the function:

```py run
def average(scores):
    return sum(scores) / len(scores)

result = average([70, 85, 64])
print(round(result, 1))
```

**Remember:** `print()` only shows a value. `return` hands it back so the rest of your program can use it.

## Functions make code reusable

```py run
def get_grade(score):
    if score >= 75:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    return "F"

for s in [82, 55, 31]:
    print(s, get_grade(s))
```

## Default values and keyword arguments

```py run
def order_data(gigabytes=1, days=30):
    return f"{gigabytes}GB valid for {days} days"

print(order_data())
print(order_data(5))
print(order_data(days=7, gigabytes=2))   # keyword arguments, in any order
```

## Returning several values

```py run
def min_max(scores):
    return min(scores), max(scores)   # returns a tuple

low, high = min_max([45, 72, 88, 61])
print(low, high)
```

## Type hints

You can label what types a function expects and returns. Python does not enforce them when the code runs, but editors like VS Code use them to warn you about mistakes.

```py run
def to_naira(dollars: float, rate: float = 1500) -> float:
    return dollars * rate

print(to_naira(20))
```

## Lambda: tiny one-line functions

```py run
students = [("Ada", 82), ("Bayo", 47), ("Chika", 91)]
students.sort(key=lambda s: s[1], reverse=True)   # sort by score
print(students)
```

## Scope

Variables created inside a function only exist inside it:

```py error
def make_message():
    message = "only inside the function"
    return message

make_message()
print(message)
```

## Practice

Write `is_even(n)` that returns True for even numbers, and `describe(name, score)` that returns a sentence with the student's grade, using `get_grade` from above.
