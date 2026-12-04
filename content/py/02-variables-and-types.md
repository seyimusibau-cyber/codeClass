---
title: Variables and Data Types
summary: Store values in variables, meet str, int, float and bool, and convert between types.
quiz:
  - q: What is the type of `3.5`?
    options: ["int", "float", "str"]
    answer: 1
    why: Numbers with a decimal point are floats.
  - q: What does `int("42") + 8` give?
    options: ["\"428\"", "50", "An error"]
    answer: 1
    why: int() turns the text "42" into the number 42, then 42 + 8 = 50.
  - q: Which is a good Python variable name?
    options: ["`first-name`", "`2nd_place`", "`first_name`"]
    answer: 2
    why: Python uses snake_case. Names cannot contain dashes or start with a number.
---

A **variable** is a name that points to a value. You create one simply by giving it a value with `=`.

```py run
name = "Chinedu"
age = 16
height = 1.72
is_student = True

print(name, age, height, is_student)
```

There is no special keyword: the first time you assign a name, Python creates the variable.

## Changing a variable

```py run
balance = 5000
print("Start:", balance)

balance = balance + 1500   # take the current value, add 1500, store it back
print("After deposit:", balance)

balance -= 2000            # shortcut for balance = balance - 2000
print("After airtime:", balance)
```

## Naming rules

- Use letters, numbers and underscores: `total_score`, `student2`
- Do not start with a number, and do not use spaces or dashes
- Names are case-sensitive: `age` and `Age` are different
- Python programmers write multi-word names in **snake_case**: `number_of_students`

## The basic types

| Type | Example | Used for |
|---|---|---|
| `str` | `"Hello"` | text (a *string*) |
| `int` | `42` | whole numbers |
| `float` | `3.75` | decimal numbers |
| `bool` | `True`, `False` | yes/no values |
| `NoneType` | `None` | "no value" |

Use `type()` to check the type of any value:

```py run
print(type("Ngozi"))
print(type(17))
print(type(98.5))
print(type(True))
print(type(None))
```

## Converting between types

Text that looks like a number is still text. Convert it with `int()`, `float()` or `str()`:

```py run
typed = "42"           # values typed by a user always arrive as text
print(typed + "8")     # joins text
print(int(typed) + 8)  # adds numbers

price = 2500
print("Price: " + str(price) + " naira")
```

If you try to add text and a number directly, Python stops with an error instead of guessing what you meant:

```py error
age = 16
print("I am " + age + " years old")
```

**Note:** This is different from JavaScript, which would silently join them into text. Python refuses and tells you exactly what went wrong, which helps you find bugs early.

## Reading input from the user

On your own computer, `input()` asks the user to type something. It always gives back a **string**:

```py
name = input("What is your name? ")
age = int(input("How old are you? "))
print("Hello", name, "next year you will be", age + 1)
```

The browser editor on this site cannot pause for typing, so the examples in this course use fixed values instead.

## Practice

Create variables for a product's name, price and quantity. Print the total cost, then convert the total to a string and print a sentence with it.
