---
title: Saving Your Work
summary: The add and commit cycle you will use every day.
quiz:
  - q: What does `git add` do?
    options: ["Uploads the file", "Chooses changes for the next commit", "Creates a new file"]
    answer: 1
    why: Nothing is saved as a version until you commit.
  - q: Which is the best commit message?
    options: ["Add opening hours to the contact page", "update", "asdf"]
    answer: 0
    why: In six months, it will still tell you what changed.
  - q: What does `git log` show?
    options: ["Errors", "Your password", "The list of commits"]
    answer: 2
    why: The newest is at the top.
---

Saving in Git has two steps:

1. **Add**: choose which changes to include
2. **Commit**: save them with a message

Think of packing a parcel. `add` puts things in the box. `commit` closes it and writes a label.

## The whole cycle

```bash session
mkdir my-site; cd my-site; git init -q
%%
echo "<h1>My site</h1>" > index.html
git status --short
git add index.html
git status --short
git commit -m "Add the home page"
git status
```

- `??` means Git sees a new file but is not watching it
- `A` means it has been added to the next commit
- "working tree clean" means everything is saved

The strange code, such as `a1b2c3d`, is the commit's **id**. Every commit has a different one.

## Change something

```bash session
mkdir my-site; cd my-site; git init -q; echo "<h1>My site</h1>" > index.html; git add .; git commit -qm "Add the home page"
%%
echo "<p>Welcome!</p>" >> index.html
git diff
git add index.html
git commit -m "Welcome visitors on the home page"
git log --oneline
```

`git diff` shows exactly what changed. A `+` line was added and a `-` line was removed. Read it before every commit, and you will catch many mistakes.

## Add many files

```bash
git add index.html style.css    # these two
git add .                       # everything in this folder
```

`git add .` is quick, but check `git status` first so you do not save something by mistake.

## Write good messages

Finish this sentence: "This commit will ...".

| Poor | Better |
|---|---|
| `fix` | `Fix the total when the basket is empty` |
| `changes` | `Add a phone number to the contact page` |
| `final version` | `Make the menu work on phones` |

## How often?

Commit each time you finish one small thing that works. Ten small commits are much more useful than one enormous one, because you can undo just one of them.

## Practice

Make a repository with a text file about you. Commit it, change two lines, look at the diff, and commit again.
