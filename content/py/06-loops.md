---
title: Loops
summary: Repeat code with for and while loops, use range(), and control loops with break and continue.
quiz:
  - q: What numbers does `range(1, 4)` produce?
    options: ["1, 2, 3, 4", "1, 2, 3", "0, 1, 2, 3"]
    answer: 1
    why: range stops before the second number.
  - q: Which loop is best for going through every item in a list?
    options: ["for", "while", "match"]
    answer: 0
    why: A for loop hands you each item in turn.
  - q: What does `break` do?
    options: ["Skips one round", "Stops the loop completely", "Restarts the loop"]
    answer: 1
    why: break exits the loop immediately.
---

## The `for` loop

A `for` loop goes through a sequence one item at a time:

```py run
subjects = ["Maths", "English", "Physics"]

for subject in subjects:
    print(f"Revising {subject}...")
```

It also works on strings, one character at a time:

```py run
for letter in "Kano":
    print(letter)
```

## `range()`: counting

```py run
for i in range(5):        # 0, 1, 2, 3, 4
    print("Question", i + 1)

print("---")
for n in range(2, 11, 2): # start 2, stop before 11, step 2
    print(n)
```

## Adding things up

```py run
total = 0
for i in range(1, 11):
    total += i
print("1 + 2 + ... + 10 =", total)
```

## Times tables

```py run
n = 7
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")
```

## `enumerate()`: position and item together

```py run
names = ["Ada", "Bayo", "Chika"]
for position, name in enumerate(names, start=1):
    print(position, name)
```

## The `while` loop

A `while` loop repeats as long as its condition is true:

```py run
savings = 0
weeks = 0

while savings < 10000:
    savings += 1500
    weeks += 1

print(f"It takes {weeks} weeks to save {savings} naira.")
```

**Watch out:** If the condition never becomes false, the loop runs forever. Always make sure something inside the loop moves it towards the end. (The editor on this site stops code that runs for more than 20 seconds.)

## `break` and `continue`

```py run
scores = [45, 62, 38, 91, 70]

for score in scores:
    if score > 90:
        print("Found a score above 90:", score)
        break

for n in range(1, 11):
    if n % 2 != 0:
        continue          # skip odd numbers
    print(n, end=" ")
print()
```

`end=" "` tells `print()` to finish with a space instead of a new line.

## Practice

Print the numbers 1 to 20, but print "Fizz" for multiples of 3, "Buzz" for multiples of 5, and "FizzBuzz" for multiples of both.
