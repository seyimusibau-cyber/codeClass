---
title: "Project: Exam Practice Quiz"
summary: Use everything from the course to build a quiz that marks answers, shows corrections and scores each subject.
quiz:
  - q: Why does each question store `answer` as a number?
    options: ["It is the index of the correct option", "Numbers are faster than text", "Python cannot compare text"]
    answer: 0
    why: Storing the position lets us compare it directly with the option the student chose.
  - q: Which structure did we use to count right answers per subject?
    options: ["A list", "A dictionary", "A tuple"]
    answer: 1
    why: A dictionary maps each subject to its counts.
---

Time to build something real: a quiz program for exam practice, the kind of tool that helps students revise past questions for WAEC, JAMB or university exams. It uses lists, dictionaries, functions, loops, conditions and f-strings.

## Step 1: The question bank

Each question is a dictionary. All the questions go in a list.

```py
questions = [
    {"subject": "Mathematics", "text": "Simplify 2^3 x 2^2", "options": ["2^5", "2^6", "4^5", "2^1"], "answer": 0},
    {"subject": "Biology", "text": "Which organelle is the powerhouse of the cell?", "options": ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], "answer": 2},
]
```

`answer` is the **index** of the correct option, so `"answer": 2` means the third option.

## Step 2: The complete program

```py run
questions = [
    {"subject": "Mathematics", "text": "Simplify 2^3 x 2^2", "options": ["2^5", "2^6", "4^5", "2^1"], "answer": 0},
    {"subject": "Biology", "text": "Which organelle is the powerhouse of the cell?", "options": ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], "answer": 2},
    {"subject": "Physics", "text": "What is the SI unit of force?", "options": ["Joule", "Newton", "Watt", "Pascal"], "answer": 1},
    {"subject": "Mathematics", "text": "What is 15% of 200?", "options": ["15", "20", "30", "45"], "answer": 2},
    {"subject": "English", "text": "Choose the correctly spelt word.", "options": ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], "answer": 1},
]


def get_grade(percent: float) -> str:
    if percent >= 75:
        return "A"
    if percent >= 60:
        return "B"
    if percent >= 50:
        return "C"
    return "F"


def mark(questions: list[dict], choices: list[int]) -> list[dict]:
    """Return one result per question, with the student's choice and whether it was right."""
    return [{**q, "choice": c, "correct": q["answer"] == c} for q, c in zip(questions, choices)]


def report(results: list[dict]) -> None:
    for r in results:
        if not r["correct"]:
            print(f"Wrong: {r['text']}")
            print(f"  You chose {r['options'][r['choice']]!r}, the answer is {r['options'][r['answer']]!r}")

    score = sum(r["correct"] for r in results)
    percent = round(score / len(results) * 100)
    print(f"\nScore: {score}/{len(results)} ({percent}%), Grade {get_grade(percent)}")

    by_subject = {}
    for r in results:
        s = by_subject.setdefault(r["subject"], {"right": 0, "total": 0})
        s["total"] += 1
        s["right"] += r["correct"]

    print("\nBy subject:")
    for subject, s in by_subject.items():
        print(f"  {subject:12} {s['right']}/{s['total']}")


student_choices = [0, 2, 3, 2, 0]
report(mark(questions, student_choices))
```

## How it works

1. **`mark()`** uses a list comprehension and `zip()` to pair each question with the student's choice. `{**q, ...}` copies the question dictionary and adds two new keys.
2. **`report()`** prints a correction for every wrong answer, using the indexes to look up the option text.
3. `sum(r["correct"] for r in results)` counts the right answers, because `True` counts as 1 and `False` as 0.
4. **`setdefault()`** creates a subject's counter the first time we see it, then the loop adds to it.

## Make it your own

1. **Add ten real questions** from a past paper in your favourite subject.
2. **Shuffle the questions** with `random.shuffle(questions)` so every session is different.
3. **Make it interactive** on your own computer: use `input()` to ask each question and read the student's answer.
4. **Save results** to a CSV file after each attempt, then calculate the student's progress over time.

## You finished the Python course!

You can now write real Python programs with variables, conditions, loops, lists, dictionaries, functions, error handling, modules and files. That is the foundation for automation, data analysis and AI.

**Where next?** Try the **pandas** library for working with spreadsheets, or read about **FastAPI** to build your own web API.
