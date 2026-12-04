---
title: Lists and Tuples
summary: Store collections in lists, change them with methods, slice them, and use list comprehensions.
quiz:
  - q: 'In `c = ["red", "green", "blue"]`, what is `c[-1]`?'
    options: ["\"red\"", "\"blue\"", "An error"]
    answer: 1
    why: Negative indexes count from the end, so -1 is the last item.
  - q: Which method adds an item to the end of a list?
    options: ["append()", "add()", "push()"]
    answer: 0
    why: append() adds one item to the end.
  - q: What is the main difference between a list and a tuple?
    options: ["Tuples can only hold numbers", "A tuple cannot be changed after it is created", "Lists cannot be looped over"]
    answer: 1
    why: Tuples are immutable. Use them for values that belong together and should not change.
---

## Lists

A **list** is an ordered collection of values in square brackets.

```py run
subjects = ["Maths", "English", "Physics"]
scores = [72, 58, 91]
mixed = ["Ada", 17, True]

print(subjects)
print(len(scores))
print(subjects[0], subjects[-1])
```

## Changing a list

```py run
queue = ["Tobi", "Musa"]

queue.append("Grace")       # add to the end
queue.insert(0, "Ibrahim")  # add at a position
print(queue)

served = queue.pop(0)       # remove and return the item at position 0
print("Served:", served, queue)

queue.remove("Musa")        # remove by value
print(queue)

queue[0] = "Tobiloba"       # replace an item
print(queue)
```

## Slicing

```py run
scores = [45, 62, 38, 91, 70, 55]
print(scores[1:4])   # items 1, 2, 3
print(scores[:3])    # first three
print(scores[-2:])   # last two
```

## Searching and sorting

```py run
fruits = ["mango", "orange", "pawpaw"]
print("orange" in fruits)
print(fruits.index("pawpaw"))

scores = [40, 100, 7, 63]
print(sorted(scores))                 # new sorted list
print(sorted(scores, reverse=True))
scores.sort()                         # sorts the list itself
print(scores)
```

## Looping through a list

```py run
scores = [72, 58, 91, 45]
total = 0
for s in scores:
    total += s
print("Average:", total / len(scores))
print("Average (built-ins):", sum(scores) / len(scores))
```

## List comprehensions

A **list comprehension** builds a new list from an old one in a single line. It is one of Python's most loved features.

```py run
scores = [72, 58, 91, 45, 66]

curved = [s + 5 for s in scores]            # transform every item
passed = [s for s in scores if s >= 60]     # keep only some items
labels = [f"{s}%" for s in scores]

print(curved)
print(passed)
print(labels)
```

Read it as: *give me `s + 5` for each `s` in `scores`*.

## Tuples

A **tuple** is like a list that cannot be changed. Use round brackets.

```py run
point = (6.45, 3.39)          # latitude, longitude of Lagos
result = ("Physics", 74)

subject, score = result       # unpacking
print(subject, score)
print(point[0])
```

Trying to change a tuple is an error:

```py error
result = ("Physics", 74)
result[1] = 80
```

**Tip:** Use a list for a collection that grows and changes (a class register). Use a tuple for a small fixed group of values (a date, a coordinate, a subject and its score).

## Practice

Make a list of five exam scores. Print the highest, the lowest and the average, then use a list comprehension to make a list of only the scores above the average.
