---
title: Strings
summary: Work with text using f-strings, indexing, slicing and string methods.
quiz:
  - q: 'What does `f"{name} is {age}"` give when name = "Ola" and age = 15?'
    options: ["\"{name} is {age}\"", "\"Ola is 15\"", "An error"]
    answer: 1
    why: An f-string replaces each {...} with the value inside it.
  - q: What is `"Python"[0:2]`?
    options: ["\"Py\"", "\"Pyt\"", "\"yt\""]
    answer: 0
    why: A slice [0:2] takes positions 0 and 1, stopping before 2.
  - q: What does `"lagos".upper()` give?
    options: ["\"Lagos\"", "\"LAGOS\"", "\"lagos\""]
    answer: 1
    why: upper() returns a new string with every letter in capitals.
---

A **string** is text inside quote marks. Single and double quotes both work.

```py run
city = "Ibadan"
greeting = 'Good morning'
print(greeting, city)
```

## f-strings: the best way to mix text and values

Put an `f` before the opening quote, then write any value inside `{ }`:

```py run
name = "Kemi"
subject = "Chemistry"
score = 81

print(f"{name} scored {score} in {subject}.")
print(f"Next year she wants {score + 10}.")
print(f"Her average is {245 / 3:.1f}")   # :.1f = one decimal place
```

**Tip:** Use f-strings whenever you build a sentence from values. They are easier to read than joining with `+` and they convert numbers for you.

## Length, indexing and slicing

```py run
word = "Abuja"
print(len(word))     # number of characters
print(word[0])       # first character (positions start at 0)
print(word[-1])      # last character (negative counts from the end)
print(word[0:3])     # slice: positions 0, 1, 2
print(word[2:])      # from position 2 to the end
```

## String methods

A **method** is a function that belongs to a value. Call it with a dot:

```py run
text = "  Python is Fun  "

print(text.upper())
print(text.lower())
print(text.strip())                  # remove spaces at both ends
print(text.strip().replace("Fun", "Powerful"))
print("Fun" in text)                 # does it contain "Fun"?
print(text.strip().startswith("Py"))
print(text.count("n"))
```

**Note:** Strings cannot be changed in place. Methods like `upper()` give you a **new** string. Store it in a variable if you want to keep it.

## Splitting and joining

```py run
subjects = "Maths,English,Biology"
parts = subjects.split(",")
print(parts)

print(" | ".join(parts))
```

## Multi-line strings

Use three quote marks for text that spans several lines:

```py run
receipt = """RECEIPT
Item:  Textbook
Price: 3500 naira"""
print(receipt)
```

## Practice

Store a full name like `"amina bello"`. Print it in title case (try `.title()`), print the number of characters, and print just the first name using `split()`.
