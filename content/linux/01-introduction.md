---
title: The Command Line
summary: What Linux and the terminal are, and how to find your way around.
quiz:
  - q: What does `pwd` show?
    options: ["Your password", "The folder you are in", "The power of your computer"]
    answer: 1
    why: It stands for print working directory.
  - q: How do you go up one folder?
    options: ["`cd ..`", "`cd up`", "`cd /`"]
    answer: 0
    why: Two dots mean the folder above. cd / goes to the very top.
  - q: What does `~` mean?
    options: ["About", "The last command", "Your home folder"]
    answer: 2
    why: cd ~ takes you home from anywhere.
---

**Linux** is a free operating system, like Windows or macOS. It runs most of the world's websites, every Android phone and the fastest supercomputers.

On servers there is usually no mouse and no pictures. You type commands in a **terminal**. It looks old, but it is fast, exact and easy to repeat.

## Get a terminal

| Computer | What to do |
|---|---|
| Linux | Open the app called Terminal |
| Mac | Open Terminal. Most commands here work the same |
| Windows | Install **WSL**: open PowerShell as administrator and run `wsl --install` |
| Android | Install Termux |

**Note:** The sessions in this course are real, recorded ones. You type what comes after the `$`. You do not type the `$` itself.

## Where am I?

```bash session
mkdir -p school/photos school/notes; echo "Maths on Monday" > school/timetable.txt
%%
pwd
ls
cd school
pwd
ls
```

- `pwd` shows the folder you are in
- `ls` lists what is inside it
- `cd` changes folder

Folders are often called **directories** in Linux. It is the same thing.

## Moving around

```bash session
mkdir -p school/photos/2026
%%
cd school/photos/2026
pwd
cd ..
pwd
cd ~
pwd
```

| Type | To go to |
|---|---|
| `cd school` | a folder inside this one |
| `cd ..` | the folder above |
| `cd ~` or just `cd` | your home folder |
| `cd /` | the very top |
| `cd -` | the folder you were in before |

## Two kinds of address

- `/home/ada/school` starts with `/`. It is a full address and works from anywhere
- `school/photos` does not start with `/`. It begins from where you are **now**

## Options

Most commands accept **options** that change what they do. They usually start with a dash:

```bash session
mkdir docs; echo "Hello" > hello.txt; echo "secret plan" > .hidden; touch -t 202601121030 hello.txt docs .hidden
%%
ls
ls -a
ls -l hello.txt
```

`-a` shows **all** files, even hidden ones whose names start with a dot. `-l` gives a **long** list with more details.

## Save yourself typing

- Press **Tab** to finish a name for you
- Press the **up arrow** to bring back old commands
- Press **Ctrl + C** to stop something
- Type `clear` to clean the screen

**Watch out:** Capital letters matter. `Photos` and `photos` are two different folders.

## Get help

Type `man ls` to read the manual for `ls`. Press `q` to leave. For a shorter version, try `ls --help`.

## Practice

Find out which folder you are in, list everything including hidden files, then go to the top folder and back home.
