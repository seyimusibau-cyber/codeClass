---
title: Branches
summary: Try an idea safely, without touching the version that works.
quiz:
  - q: Why use a branch?
    options: ["To make the repo smaller", "To work on something without affecting the main version", "To back up your files"]
    answer: 1
    why: If the idea fails, you delete the branch and nothing is harmed.
  - q: What does `git switch -c dark-mode` do?
    options: ["Creates a branch called dark-mode and moves to it", "Deletes a branch", "Merges a branch"]
    answer: 0
    why: c means create. Without it, you move to a branch that already exists.
  - q: Where should you be when you bring in finished work?
    options: ["On the new branch", "Anywhere", "On the branch that will receive it, usually main"]
    answer: 2
    why: git merge brings another branch into the one you are on.
---

Your website works. You want to try a dark design, but it will take days and may not be any good. A **branch** gives you a separate copy to play with, while `main` stays as it was.

## Make one

```bash session
mkdir my-site; cd my-site; git init -q; echo "background: white" > style.css; git add .; git commit -qm "Add a style"
%%
git switch -c dark-mode
echo "background: black" > style.css
git commit -am "Try a dark background"
git branch
```

The `*` shows where you are. (`-am` adds and commits together, but only for files Git already knows.)

Older guides use `git checkout -b dark-mode`. It does the same thing.

## Move between branches

```bash session
mkdir my-site; cd my-site; git init -q; echo "background: white" > style.css; git add .; git commit -qm "Add a style"; git switch -qc dark-mode; echo "background: black" > style.css; git commit -qam "Try a dark background"
%%
cat style.css
git switch main
cat style.css
```

The file on your disk really changed. Git swapped it for the version on `main`.

**Tip:** Commit your work before you switch. If you are not ready to commit, `git stash` puts your changes aside and `git stash pop` brings them back.

## Bring it together

You like the dark design, so **merge** it into `main`:

```bash session
mkdir my-site; cd my-site; git init -q; echo "background: white" > style.css; git add .; git commit -qm "Add a style"; git switch -qc dark-mode; echo "background: black" > style.css; git commit -qam "Try a dark background"; git switch -q main
%%
git merge dark-mode
cat style.css
git branch -d dark-mode
git log --oneline
```

First go to the branch that will **receive** the work. Then merge the other one into it. Afterwards, delete the branch. Its commits are safe in `main`.

"Fast-forward" means nothing new had happened on `main`, so Git only had to move it forward.

## When both have changed

```bash session
mkdir my-site; cd my-site; git init -q; echo "Home" > index.html; git add .; git commit -qm "Add home page"; git switch -qc about; echo "About us" > about.html; git add .; git commit -qm "Add about page"; git switch -q main; echo "Contact" > contact.html; git add .; git commit -qm "Add contact page"
%%
git merge about --no-edit
git log --oneline --graph
```

Git made a **merge commit** that joins the two lines. The `--graph` option draws them for you.

## Good habits

- Keep `main` working at all times
- Make one branch for each job: `fix-login`, `add-search`
- Merge small branches often. A branch that lives for months is painful to merge

## Practice

Make a branch, change a file in it, go back to `main`, check that the file is unchanged, then merge.
