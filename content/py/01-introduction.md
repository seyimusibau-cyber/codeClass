---
title: Python Introduction
summary: What Python is, what people build with it, and how to run your first line of code.
quiz:
  - q: What does `print()` do?
    options: ["Sends a file to a printer", "Shows a value as output", "Creates a variable"]
    answer: 1
    why: print() displays whatever you give it.
  - q: How does Python mark which lines belong inside a block?
    options: ["Curly braces { }", "Indentation (spaces at the start of the line)", "Semicolons"]
    answer: 1
    why: Python uses indentation instead of braces. It makes code tidy by design.
  - q: Which of these is Python widely used for?
    options: ["Data analysis and AI", "Automation scripts", "Web back ends", "All of these"]
    answer: 3
    why: Python is a general-purpose language used in all of these areas.
---

**Python** is a programming language famous for being easy to read. Its code often looks close to plain English, which makes it one of the best first languages to learn.

It is also one of the most powerful. Python runs the data analysis at banks, the AI models behind chatbots, the back end of Instagram, and millions of small scripts that save people hours of boring work.

## What can you build with Python?

- **Data and AI:** analyse spreadsheets, draw charts, train machine-learning models
- **Automation:** rename 500 files, send reports, fill in forms automatically
- **Web back ends:** with frameworks like Django and FastAPI
- **Tools and games:** command-line tools, simple games, bots

## Your first line of Python

Press **Try it yourself**, then **Run**. The first run downloads Python into your browser, which takes a few seconds.

```py run
print("Hello, world!")
```

`print()` shows whatever you put inside the brackets. Try changing the message and running it again.

```py run
print("My name is Ada")
print(10 + 5)
print("Lagos", "Abuja", "Kano")
```

Python worked out `10 + 5` for you. When you give `print()` several values separated by commas, it prints them with spaces in between.

## Python cares about indentation

Many languages use curly braces `{ }` to group lines of code. Python uses **indentation**: the spaces at the start of a line.

```py run
score = 72

if score >= 50:
    print("You passed!")
    print("Well done.")

print("This line always runs")
```

The two indented lines belong to the `if`. The last line is not indented, so it runs no matter what. Use **4 spaces** for each level of indentation.

**Watch out:** Mixing up indentation is the most common beginner error in Python. If Python complains about an `IndentationError`, check that lines in the same block line up exactly.

## Comments

A comment starts with `#`. Python ignores everything after it on that line.

```py run
# This is a comment: a note for humans
print("Comments are ignored")  # comments can go at the end of a line too
```

## Running Python on your computer

1. Download Python from **python.org** (on Windows, tick "Add Python to PATH" during installation).
2. Save your code in a file such as `hello.py`.
3. Run it in a terminal:

```bash
python3 hello.py
```

**Tip:** You do not need to install anything to follow this course. Every "Try it yourself" box runs real Python in your browser.

## What's next?

In the next lesson you will store information in **variables** and meet Python's basic data types.
