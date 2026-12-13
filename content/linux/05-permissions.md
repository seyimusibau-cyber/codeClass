---
title: Users and Permissions
summary: Who can read, change and run each file, and how to use sudo carefully.
quiz:
  - q: What does `rw-r--r--` mean?
    options: ["Everyone can change the file", "The owner can read and write, and everyone else can only read", "Nobody can read it"]
    answer: 1
    why: The three groups are the owner, the group and everyone else.
  - q: A script says "Permission denied" when you run it. What might fix it?
    options: ["`chmod +x script.sh`", "`rm script.sh`", "`cat script.sh`"]
    answer: 0
    why: x is the permission to run a file.
  - q: Why is `chmod 777` a bad habit?
    options: ["It deletes the file", "It is slow", "Anyone on the computer can change the file"]
    answer: 2
    why: Give only the access that is needed.
---

Many people can share one Linux computer, so every file has an **owner** and rules about who can do what.

```bash session
echo "Exam answers" > answers.txt; touch -t 202601121030 answers.txt
%%
ls -l answers.txt
```

Look at the first part, `-rw-r--r--`. Split it up:

| Part | Who | Means |
|---|---|---|
| `-` | | A file (`d` would be a folder) |
| `rw-` | the **owner** | can read and write |
| `r--` | the **group** | can only read |
| `r--` | **everyone else** | can only read |

`r` is read, `w` is write, `x` is run (execute) and `-` means "not allowed".

After that come the owner's name, the group, the size in bytes, the date and the file name.

## Change permissions

```bash session
echo "Exam answers" > answers.txt; touch -t 202601121030 answers.txt
%%
chmod go-r answers.txt
ls -l answers.txt
chmod u-w answers.txt
ls -l answers.txt
```

- `go-r`: from the **g**roup and **o**thers, take away **r**ead
- `u-w`: from the **u**ser (the owner), take away **w**rite

`+` gives and `-` takes away.

## The number way

You will often see numbers. Read is 4, write is 2 and run is 1. Add them up for each group:

| Number | Means | Good for |
|---|---|---|
| `600` | Only the owner can read and write | Private keys and passwords |
| `644` | Owner can write, everyone can read | Normal files |
| `755` | Owner can do everything, others can read and run | Programs and folders |

```bash session
touch key.txt page.html run.sh; touch -t 202601121030 key.txt page.html run.sh
%%
chmod 600 key.txt
chmod 644 page.html
chmod 755 run.sh
ls -l key.txt page.html run.sh
```

## Run a script

```bash session
printf '#!/bin/bash\necho "It works!"\n' > hello.sh
%%
./hello.sh
chmod +x hello.sh
./hello.sh
```

A new file is not allowed to run until you say so. `./` means "the one in this folder".

## sudo: do it as the boss

Some jobs, such as installing programs, need the **administrator**, who is called `root`. Put `sudo` in front:

```bash
sudo apt update
```

It asks for **your** password. Nothing appears while you type, not even dots. That is normal.

**Watch out:** With `sudo`, Linux assumes you know what you are doing. Do not add it just because something failed. First find out **why** it failed. And avoid `chmod 777`, which lets anyone change the file.

## Who am I?

`whoami` shows your user name, and `groups` shows the groups you are in. To give a file to someone else, use `sudo chown bayo report.txt`.

## Practice

Make a file that only you can read and write. Check it with `ls -l`.
