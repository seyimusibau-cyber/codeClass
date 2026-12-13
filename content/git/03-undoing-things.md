---
title: Looking Back and Undoing
summary: See old versions and fix mistakes without panic.
quiz:
  - q: You changed a file and want the last saved version back. Which command?
    options: ["`git delete file`", "`git restore file`", "`git commit file`"]
    answer: 1
    why: It throws away changes you have not committed, so be sure first.
  - q: What does `git revert` do?
    options: ["Makes a new commit that undoes an old one", "Deletes the history", "Goes back to the first commit"]
    answer: 0
    why: Nothing is lost, so it is safe even when others have your commits.
  - q: Why be careful with `git reset --hard`?
    options: ["It is slow", "It needs the internet", "It throws away changes you have not saved"]
    answer: 2
    why: Work that was never committed cannot be brought back.
---

## See the story

```bash session
mkdir shop; cd shop; git init -q; echo "Pens: 100" > prices.txt; git add .; git commit -qm "Add pen price"
echo "Bags: 5000" >> prices.txt; git commit -qam "Add bag price"
echo "Desks: 9000" >> prices.txt; git commit -qam "Add desk price"
%%
git log --oneline
git show HEAD
git show HEAD~1:prices.txt
```

- `HEAD` means "the commit I am on now"
- `HEAD~1` means one commit before that, and `HEAD~2` means two before
- `git show HEAD~1:prices.txt` shows a file as it was then

## I broke a file and have not committed it

```bash session
mkdir shop; cd shop; git init -q; echo "Pens: 100" > prices.txt; git add .; git commit -qm "Add pen price"
%%
echo "oops" > prices.txt
git status --short
git restore prices.txt
cat prices.txt
```

**Watch out:** `git restore` throws away your unsaved changes for ever. Run `git diff` first to see what you would lose.

## I added a file by mistake

```bash session
mkdir shop; cd shop; git init -q; echo "Pens: 100" > prices.txt; git add .; git commit -qm "Add pen price"
%%
echo "private" > diary.txt
git add .
git status --short
git restore --staged diary.txt
git status --short
```

The file is still there. It is just not in the next commit any more.

## My last message was wrong

```bash
git commit --amend -m "Add the price of pens"
```

Only do this if you have **not** pushed the commit yet, because it replaces the commit with a new one.

## A commit was a mistake

`git revert` makes a **new** commit that does the opposite:

```bash session
mkdir shop; cd shop; git init -q; echo "Pens: 100" > prices.txt; git add .; git commit -qm "Add pen price"
echo "Cars: 5" >> prices.txt; git commit -qam "Add car price"
%%
cat prices.txt
git revert --no-edit HEAD > /dev/null
cat prices.txt
git log --oneline
```

The mistake and the fix are both in the history, so nothing is hidden and nobody gets confused. This is the safe way when you work with others.

## Which one do I need?

| Situation | Command |
|---|---|
| Undo changes I have not added | `git restore file` |
| Take a file out of the next commit | `git restore --staged file` |
| Fix my last commit, not pushed yet | `git commit --amend` |
| Undo a commit that others may have | `git revert <id>` |
| I think I lost a commit | `git reflog` |

`git reflog` lists everywhere you have been. If you ever "lose" a commit, it is almost always in there.

**Remember:** If it was committed, you can nearly always get it back. If it was not, you probably cannot. So commit often.

## Practice

Make three commits, revert the second one, and check that the third is still there.
