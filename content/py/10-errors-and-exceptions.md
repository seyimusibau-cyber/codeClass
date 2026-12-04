---
title: Errors and Exceptions
summary: Read Python error messages, handle problems with try and except, and raise your own errors.
quiz:
  - q: Which error happens when you look up a dictionary key that does not exist?
    options: ["IndexError", "KeyError", "TypeError"]
    answer: 1
    why: A missing dictionary key raises KeyError.
  - q: What does an except block do?
    options: ["Runs only if an error happened in the try block", "Always runs", "Stops the program"]
    answer: 0
    why: except catches the error so your program can respond instead of crashing.
  - q: What does `int("abc")` raise?
    options: ["ValueError", "NameError", "KeyError"]
    answer: 0
    why: The text cannot be turned into a number, so int() raises ValueError.
---

Errors are normal. Every programmer sees them all day. The skill is reading them calmly and fixing the cause.

## Reading an error message

The **last line** of an error tells you what went wrong:

```py error
scores = [72, 58, 91]
print(scores[5])
```

Common errors you will meet:

| Error | Usually means |
|---|---|
| `NameError` | you used a variable that does not exist (often a typo) |
| `TypeError` | wrong type, e.g. adding text to a number |
| `ValueError` | right type, bad value, e.g. `int("abc")` |
| `IndexError` | a list position that does not exist |
| `KeyError` | a dictionary key that does not exist |
| `ZeroDivisionError` | dividing by zero |

```py error
student_name = "Ada"
print(studen_name)
```

## Handling errors with `try` and `except`

Some errors are expected, for example when a user types letters where you need a number. Catch them so the program can carry on:

```py run
for typed in ["42", "forty", "7"]:
    try:
        number = int(typed)
        print(f"{typed!r} -> {number * 2}")
    except ValueError:
        print(f"{typed!r} is not a whole number, please try again")
```

`!r` shows the value with quote marks, which makes it clear it was text.

## Catching several kinds of error

```py run
def safe_average(scores):
    try:
        return sum(scores) / len(scores)
    except ZeroDivisionError:
        return 0
    except TypeError:
        return None

print(safe_average([70, 80]))
print(safe_average([]))
print(safe_average(["70", 80]))
```

## `else` and `finally`

```py run
try:
    result = 100 / 4
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Worked:", result)      # runs only when there was no error
finally:
    print("Done")                 # always runs
```

## Raising your own errors

If a function gets a value that makes no sense, `raise` an error with a clear message:

```py run
def set_score(score):
    if not 0 <= score <= 100:
        raise ValueError(f"score must be between 0 and 100, got {score}")
    return score

try:
    set_score(150)
except ValueError as err:
    print("Problem:", err)
```

**Watch out:** Do not wrap everything in `try` with a bare `except:` that hides every error. Catch only the errors you expect and know how to handle. Hidden errors become bugs that are very hard to find.

## Practice

Write a function `parse_score(text)` that converts text to an integer, returns `None` if the text is not a number, and raises a `ValueError` if the number is outside 0 to 100.
