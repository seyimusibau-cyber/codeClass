---
title: Merge Conflicts
summary: What to do when two people change the same line. It is easier than it looks.
quiz:
  - q: When does a conflict happen?
    options: ["Every time you merge", "When two branches change the same lines in different ways", "When a file is too big"]
    answer: 1
    why: Git will not guess which one you want, so it asks you.
  - q: What is between `<<<<<<< HEAD` and `=======`?
    options: ["The version on the branch you are on", "The version from the other branch", "An error message"]
    answer: 0
    why: The other branch's version is below the equals signs.
  - q: What do you do after editing the file?
    options: ["Delete the branch", "Start again", "Remove the markers, `git add` the file, then commit"]
    answer: 2
    why: Adding the file tells Git that you have solved it.
---

Git joins most changes by itself. But if two branches change the **same line** in different ways, it cannot know which one you want. It stops and asks. This is a **conflict**. Nothing is broken.

## Make one on purpose

On `main`, someone changed the price to 1,500. On the `sale` branch, someone changed it to 900.

```bash session
mkdir shop; cd shop; git init -q; printf 'Pens\nPrice: 1200\nIn stock\n' > pens.txt; git add .; git commit -qm "Add pens"; git switch -qc sale; printf 'Pens\nPrice: 900\nIn stock\n' > pens.txt; git commit -qam "Lower the price for the sale"; git switch -q main; printf 'Pens\nPrice: 1500\nIn stock\n' > pens.txt; git commit -qam "Raise the price"
%%
git merge sale
cat pens.txt
git status --short
```

Git has put **both** versions in the file:

| Part | Meaning |
|---|---|
| `<<<<<<< HEAD` | Start of **my** version (the branch I am on) |
| `=======` | The middle |
| `>>>>>>> sale` | End of **their** version (the branch I am merging) |

`UU` in the status means both sides changed this file.

## Solve it

1. Open the file and find the markers.
2. Decide what is right: mine, theirs, or a mix. If you are not sure, **ask the other person**.
3. Delete all three marker lines.
4. Add the file and commit.

```bash session
mkdir shop; cd shop; git init -q; printf 'Pens\nPrice: 1200\nIn stock\n' > pens.txt; git add .; git commit -qm "Add pens"; git switch -qc sale; printf 'Pens\nPrice: 900\nIn stock\n' > pens.txt; git commit -qam "Lower the price for the sale"; git switch -q main; printf 'Pens\nPrice: 1500\nIn stock\n' > pens.txt; git commit -qam "Raise the price"; git merge -q sale > /dev/null 2>&1
%%
printf 'Pens\nPrice: 1500 (sale price: 900)\nIn stock\n' > pens.txt
git add pens.txt
git commit -m "Merge the sale price"
git log --oneline --graph
```

We used `printf` to write the fixed file here. You would use your editor. VS Code shows buttons such as **Accept Current Change** above each conflict.

## I want to stop

```bash
git merge --abort
```

Everything goes back to how it was before the merge. You can try again later.

## Check before you commit

Search for markers you may have missed:

```bash
grep -rn "<<<<<<<" .
```

Then **run your program**. A file with no markers can still be wrong.

## Have fewer conflicts

- Merge or pull often, so branches stay close together
- Keep branches small
- Tell your team which file you are working on
- Do not reformat a whole file in the same commit as a real change

## Practice

Make a conflict on purpose, as above, and solve it. After two or three times, it will not scare you.
