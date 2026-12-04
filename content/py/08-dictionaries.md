---
title: Dictionaries and Sets
summary: Store labelled data in dictionaries, loop over keys and values, and remove duplicates with sets.
quiz:
  - q: 'Given `s = {"name": "Ife", "age": 15}`, how do you get the name?'
    options: ["`s.name`", "`s[\"name\"]`", "`s[0]`"]
    answer: 1
    why: Dictionary values are looked up by their key in square brackets.
  - q: What does `s.get("phone", "none")` return when there is no "phone" key?
    options: ["An error", "None", "\"none\""]
    answer: 2
    why: get() returns the default you give it when the key is missing.
  - q: What is special about a set?
    options: ["It keeps items in sorted order", "It cannot contain duplicates", "It can only hold strings"]
    answer: 1
    why: A set keeps each value only once.
---

## Dictionaries

A **dictionary** stores **key: value** pairs. Instead of positions, you look things up by name.

```py run
student = {
    "name": "Ifeoma",
    "age": 15,
    "class": "SS2",
}

print(student["name"])
print(student["class"])
```

## Adding, changing and removing

```py run
student = {"name": "Ifeoma", "age": 15}

student["age"] = 16              # change
student["school"] = "Queen's College"   # add
del student["name"]              # remove
print(student)
```

## Safe lookups with `get()`

Looking up a key that does not exist is an error:

```py error
student = {"name": "Ifeoma"}
print(student["phone"])
```

Use `get()` to supply a default instead:

```py run
student = {"name": "Ifeoma"}
print(student.get("phone", "no phone number"))
print("phone" in student)
```

## Looping over a dictionary

```py run
scores = {"Maths": 78, "English": 64, "Physics": 85}

for subject, score in scores.items():
    print(f"{subject}: {score}")

print(list(scores.keys()))
print(sum(scores.values()))
```

## Counting with a dictionary

A classic use: counting how often things appear.

```py run
answers = ["B", "A", "B", "C", "B", "A"]
counts = {}
for a in answers:
    counts[a] = counts.get(a, 0) + 1
print(counts)
```

## Lists of dictionaries

This is how most real data looks, for example rows from a spreadsheet:

```py run
class_list = [
    {"name": "Ada", "score": 82},
    {"name": "Bayo", "score": 47},
    {"name": "Chika", "score": 91},
]

for s in class_list:
    status = "pass" if s["score"] >= 50 else "fail"
    print(f"{s['name']:6} {s['score']:3}  {status}")

best = max(class_list, key=lambda s: s["score"])
print("Top student:", best["name"])
```

`{s['name']:6}` pads the name to 6 characters so the columns line up.

## Sets

A **set** holds unique values, so duplicates disappear:

```py run
visited = ["Lagos", "Abuja", "Lagos", "Kano", "Abuja"]
unique = set(visited)
print(unique)
print(len(unique), "different cities")

js_class = {"Ada", "Bayo", "Chika"}
py_class = {"Chika", "Dapo"}
print(js_class & py_class)   # in both classes
print(js_class | py_class)   # in either class
```

**Note:** Sets have no fixed order, so the items may print in a different order on your computer.

## Practice

Create a dictionary of five subjects and scores. Print each subject with "pass" or "fail", then print the subject with the highest score.
