---
title: Git Introduction
summary: What Git and GitHub are, the difference between them, and how to set up.
quiz:
  - q: What is the difference between Git and GitHub?
    options: ["They are the same", "Git saves versions on your computer, and GitHub is a website that hosts them", "GitHub is the new name for Git"]
    answer: 1
    why: You can use Git with no internet at all.
  - q: What is a commit?
    options: ["A saved version of your project, with a message", "A type of file", "A promise to finish"]
    answer: 0
    why: You can always go back to a commit.
  - q: What is a repository?
    options: ["A backup disk", "A list of users", "A project folder that Git is watching"]
    answer: 2
    why: People often say repo for short.
---

Have you ever had files like these?

```text
essay.docx
essay-final.docx
essay-final-2.docx
essay-REALLY-final.docx
```

**Git** solves this. It remembers every version of your project, who changed what, when and why. You keep one copy of each file, and you can go back whenever you like.

## Git is not GitHub

| Git | GitHub |
|---|---|
| A program on your computer | A website |
| Saves versions of your files | Keeps a copy online and helps teams work together |
| Works with no internet | Needs the internet |

GitLab and Bitbucket are websites like GitHub. They all use Git.

## Three words you need

- A **repository** (or *repo*) is a project folder that Git is watching
- A **commit** is a saved version, with a short message
- A **branch** is a separate line of work. You will meet it later

## Install it

```bash
git --version
```

If that shows a number, you already have it. If not, get it from [git-scm.com](https://git-scm.com). You type Git commands in a terminal. If that is new to you, take the first two lessons of our [Linux course](../linux/index.html).

## Tell Git who you are

Do this once on each computer:

```bash
git config --global user.name "Ada Obi"
git config --global user.email "ada@example.com"
git config --global init.defaultBranch main
```

Git writes this name and email in **every** commit, and everyone who can see the project can see them. If you want to keep your email private, GitHub can give you a special one: look in your GitHub settings, under **Emails**.

## Your first repository

```bash session
mkdir my-site
cd my-site
git init | sed "s|$HOME|/home/ada|"
git status
```

`git init` starts watching this folder. `git status` tells you what is going on. Use it all the time, because it usually tells you what to do next as well.

**Note:** The sessions in this course are real. You type what comes after the `$`.

## Practice

Install Git, set your name and email, and make a repository called `practice`.
