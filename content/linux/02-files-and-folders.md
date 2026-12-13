---
title: Files and Folders
summary: Create, copy, move, rename and delete, safely.
quiz:
  - q: How do you rename `old.txt` to `new.txt`?
    options: ["`rename old.txt`", "`mv old.txt new.txt`", "`cp old.txt new.txt`"]
    answer: 1
    why: In Linux, renaming is moving a file to a new name.
  - q: Where do files go after `rm`?
    options: ["Nowhere, they are gone", "To the recycle bin", "To your home folder"]
    answer: 0
    why: There is no undo, so check before you press Enter.
  - q: What does `*.txt` match?
    options: ["Only a file called *.txt", "Every file", "Every name that ends in .txt"]
    answer: 2
    why: The star stands for any characters.
---

## Make things

```bash session
mkdir projects
touch notes.txt
ls
mkdir -p projects/website/images
ls projects/website
```

- `mkdir` makes a folder. With `-p`, it makes all the folders on the way
- `touch` makes an empty file

## Copy, move and rename

```bash session
echo "Buy pens" > notes.txt; mkdir backup
%%
cp notes.txt backup/
ls backup
mv notes.txt shopping.txt
ls
mv shopping.txt backup/
ls backup
```

`mv` does two jobs. Give it a folder and it **moves** the file. Give it a new name and it **renames** the file.

To copy a whole folder, add `-r`, which means "and everything inside":

```bash
cp -r website website-backup
```

**Watch out:** `cp` and `mv` replace an existing file without asking. Add `-i` and they ask first.

## Delete

```bash session
touch old.txt keep.txt; mkdir empty
%%
rm old.txt
rmdir empty
ls
```

`rmdir` only removes **empty** folders, so it is safe. `rm -r folder` removes a folder and **everything** in it.

**Watch out:** There is no recycle bin. Before you use `rm` with a pattern, run `ls` with the same pattern to see what would go. Never run an `rm -rf` command from the internet unless you understand every letter of it.

## Many files at once

```bash session
touch jan.txt feb.txt mar.txt photo1.jpg photo2.jpg photo10.jpg
%%
ls *.txt
ls photo?.jpg
ls photo*.jpg
echo {jan,feb}.txt
```

- `*` matches any number of characters
- `?` matches exactly one

## Names with spaces

```bash session
mkdir "My Photos"
ls
cd "My Photos"
pwd
```

A space normally separates two things, so put quotes around names that have one. Most people avoid spaces and write `my-photos`.

## The main folders

| Folder | What is in it |
|---|---|
| `/home` | Each person's files |
| `/etc` | Settings |
| `/var/log` | Logs: what programs have been doing |
| `/tmp` | Temporary files, which may be deleted |
| `/usr/bin` | Programs |

## Practice

Make a folder called `trip` with three text files in it. Copy the folder, rename the copy, then delete one file from it.
