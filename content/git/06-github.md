---
title: GitHub
summary: Put your project online, get it on another computer, and keep both in step.
quiz:
  - q: What does `git push` do?
    options: ["Saves your files", "Sends your commits to GitHub", "Downloads changes"]
    answer: 1
    why: Only committed work is sent.
  - q: What does `git pull` do?
    options: ["Gets new commits and merges them into your branch", "Deletes your changes", "Opens GitHub"]
    answer: 0
    why: It is a fetch followed by a merge.
  - q: You pushed a password by mistake. What must you do first?
    options: ["Delete the file and push again", "Make the repo private", "Change that password straight away"]
    answer: 2
    why: The old version stays in the history, and others may already have it.
---

## Put a project online

1. Make a free account at [github.com](https://github.com) and switch on two-factor sign-in.
2. Click **New repository** and give it a name. Leave every box unticked if you already have a project on your computer.
3. GitHub shows you the commands. They look like this:

```bash
git remote add origin https://github.com/ada/my-site.git
git push -u origin main
```

- `origin` is a short name for the address on GitHub
- `-u` remembers the link, so next time you only type `git push`

**Note:** GitHub does not accept your account password here. The first time you push, a browser window may open to sign you in. If it does not, install GitHub's own tool and run `gh auth login`, or use an [SSH key](../linux/networks-and-servers.html).

## See it work

Here we use a folder in place of GitHub. The commands are the same.

```bash session
git init -q --bare github.git; git init -q my-site; cd my-site; echo "Home" > index.html; git add .; git commit -qm "Add home page"
%%
git remote add origin ~/github.git
git push -q -u origin main
git status
```

## Get a project

```bash
git clone https://github.com/ada/my-site.git
```

You get all the files **and** the full history.

## Stay in step

Bayo copied the project and pushed a change. Ada gets it with `git pull`:

```bash session
git init -q --bare github.git; git init -q ada-site; cd ada-site; echo "Home" > index.html; git add .; git commit -qm "Add home page"; git remote add origin ~/github.git; git push -q -u origin main 2>/dev/null; cd ~; git clone -q github.git bayo-site; cd bayo-site; echo "Contact" > contact.html; git add .; git commit -qm "Add contact page"; git push -q; cd ~/ada-site
%%
ls
git pull -q
ls
git log --oneline
```

A good daily habit:

1. `git pull` before you start
2. work, add, commit
3. `git pull` again, then `git push`

If `git push` is **rejected**, someone pushed before you. Pull first, then push again.

**Watch out:** Never use `git push --force` on a shared branch. It can wipe out other people's work.

## Write a README

GitHub shows the file `README.md` on the front page of your project. Say what it does, how to run it, and who made it. It is the first thing an employer reads.

## Public or private?

A **public** repo can be seen by anyone in the world. **Private** is only for you and the people you invite. Before you make something public, check it for passwords, keys and personal information.

If a secret gets out, deleting the file is **not** enough, because it is still in the history. Change the password or cancel the key first. Then clean up.

## Practice

Put one of your projects on GitHub with a README. Then clone it into another folder and make sure it works.
