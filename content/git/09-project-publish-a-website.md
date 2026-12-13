---
title: "Project: Publish a Website"
summary: Build a small site with Git from the first commit to a live page on GitHub.
quiz:
  - q: Why make a branch for the contact page?
    options: ["Git needs one for every file", "`main` stays working while you build it", "It makes the site faster"]
    answer: 1
    why: If something goes wrong, the live version is not affected.
  - q: What does GitHub Pages do?
    options: ["Puts the files in your repo online as a website, for free", "Prints your code", "Writes your README"]
    answer: 0
    why: It suits sites made of HTML, CSS and JavaScript.
  - q: You want to undo the last change on the live site. What is safest?
    options: ["Delete the repo", "`git push --force`", "`git revert`, then push"]
    answer: 2
    why: It adds a new commit that undoes the change, and keeps the history.
---

Let's do what developers do every week: start a project, build it in small steps, and put it online.

## 1. Start

```bash session
mkdir ada-site && cd ada-site
git init -q
cat > index.html << 'END'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Ada Obi</title></head>
<body><h1>Ada Obi</h1><p>I am learning to build websites.</p></body>
</html>
END
printf '# Ada site\n\nMy first website.\n' > README.md
printf '.DS_Store\n*.log\n' > .gitignore
git add .
git status --short
git commit -qm "Start the site with a home page"
```

## 2. Add a page on a branch

```bash session
mkdir ada-site; cd ada-site; git init -q; echo "<h1>Ada Obi</h1>" > index.html; echo "# Ada site" > README.md; git add .; git commit -qm "Start the site with a home page"
%%
git switch -c contact-page
echo '<h1>Contact</h1>' > contact.html
echo '<a href="contact.html">Contact</a>' >> index.html
git diff
git add .
git commit -qm "Add a contact page and link to it"
git switch main
git merge contact-page
git log --oneline
```

## 3. Put it on GitHub

Make an empty **public** repository called `ada-site`, then:

```bash
git remote add origin https://github.com/YOUR-NAME/ada-site.git
git push -u origin main
```

## 4. Make it live

1. On GitHub, open your repo and click **Settings**, then **Pages**.
2. Under **Source**, choose **Deploy from a branch**.
3. Choose `main` and `/ (root)`, then **Save**.
4. Wait a minute or two. Your site is at `https://YOUR-NAME.github.io/ada-site/`.

Now every `git push` updates the live site.

## 5. Undo a mistake on the live site

```bash session
mkdir ada-site; cd ada-site; git init -q; echo "<h1>Ada Obi</h1>" > index.html; git add .; git commit -qm "Start the site with a home page"
echo "<blink>BUY NOW</blink>" >> index.html; git commit -qam "Add a flashing advert"
%%
git log --oneline
git revert --no-edit HEAD > /dev/null
cat index.html
git log --oneline
```

Then `git push`, and the live site is fixed.

## Make it your own

1. Use your page from the [HTML course](../html/index.html) and your styles from the [CSS course](../css/index.html).
2. Write a better README: what it is, a picture, and what you learned.
3. Open an issue for each thing you want to add, and close each one with a pull request.

## A card to keep

| I want to | Command |
|---|---|
| See what is going on | `git status` |
| See what I changed | `git diff` |
| Save a version | `git add .` then `git commit -m "..."` |
| Start something new | `git switch -c name` |
| Send my work | `git push` |
| Get others' work | `git pull` |
| Throw away unsaved changes | `git restore file` |
| Undo an old commit | `git revert <id>` |

Well done for finishing the course!
