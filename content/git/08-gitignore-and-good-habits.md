---
title: Ignoring Files and Good Habits
summary: Keep secrets and junk out of your project, and find out when a bug appeared.
quiz:
  - q: You add `.env` to `.gitignore`, but Git was already tracking it. What happens?
    options: ["Git removes it from the history", "Git keeps tracking it until you run `git rm --cached .env`", "The file is deleted"]
    answer: 1
    why: .gitignore only affects files Git is not already tracking.
  - q: Which of these should NOT be in a repo?
    options: ["API keys", "README.md", "Your source code"]
    answer: 0
    why: Anyone with access to the repo, now or later, could use them.
  - q: What does `git bisect` help you find?
    options: ["The biggest file", "Who is online", "The commit that introduced a bug"]
    answer: 2
    why: It checks the middle of the history again and again, so it needs very few steps.
---

## Tell Git what to ignore

Some files should never be saved: secrets, downloaded packages, and files your computer makes by itself. List them in a file called `.gitignore`:

```bash session
mkdir app; cd app; git init -q; mkdir node_modules; touch node_modules/big.js; echo "KEY=123" > .env; echo "console.log(1)" > app.js; touch debug.log
%%
git status --short
printf 'node_modules/\n.env\n*.log\n' > .gitignore
git status --short
```

Now Git only sees the files that matter. Save the `.gitignore` too, so your team ignores the same things.

| Line | Ignores |
|---|---|
| `node_modules/` | that folder |
| `.env` | that file |
| `*.log` | every file ending in `.log` |
| `!keep.log` | makes an exception: do save this one |

GitHub has ready-made lists for every language when you create a repo.

## It was already saved

`.gitignore` does not affect files Git is already tracking. Stop tracking them like this:

```bash session
mkdir app; cd app; git init -q; echo "KEY=123" > .env; echo "console.log(1)" > app.js; git add .; git commit -qm "First version"
%%
echo ".env" > .gitignore
git rm --cached .env
git add .gitignore
git commit -qm "Stop tracking .env"
ls -a | grep env
```

The file is still on your computer, but not in new commits.

**Watch out:** It **is** still in the old commits. If it held a real key, cancel that key now and make a new one.

## Mark a version

When you release something, give that commit a name:

```bash session
mkdir app; cd app; git init -q; echo "v1" > app.js; git add .; git commit -qm "Finish the first version"
%%
git tag -a v1.0.0 -m "First release"
git tag
git log --oneline
```

Many projects number their versions like `2.4.1`: the first number changes when something old stops working, the second when there is something new, and the third for a fix.

## Who wrote this line?

```bash session
mkdir app; cd app; git init -q; echo "price = 100" > app.py; git add .; git commit -qm "Set the price"
echo "tax = 0.075" >> app.py; git commit -qam "Add tax" --author "Bayo Ade <bayo@example.com>"
%%
git blame --date=short app.py
git log --oneline -- app.py
```

`git blame` has an unfriendly name, but it is for **understanding**. Find the commit, read its message, and you learn why the line is there.

## When did it break?

It worked last month and now it doesn't. There are 200 commits in between. `git bisect` finds the bad one in about 8 steps:

```bash
git bisect start
git bisect bad              # it is broken now
git bisect good v1.0.0      # it worked here
# Git takes you to the middle. Test it, then type "git bisect good" or "git bisect bad"
git bisect reset            # finish
```

This is one more reason for small commits. When bisect points at a commit with five changed lines, you have found your bug.

## Seven good habits

1. Commit small, commit often.
2. Write messages your future self will understand.
3. Run `git status` and `git diff` before every commit.
4. Keep `main` working.
5. Pull before you start.
6. Never commit secrets.
7. Push at least once a day. A laptop can be lost, but GitHub still has your work.

## Practice

Add a `.gitignore` to one of your projects. Check with `git status` that it does what you expect.
