---
title: "Project: Your Own Profile Page"
summary: Build a complete page about yourself with everything you have learned, then put it online.
quiz:
  - q: What should you check before sharing the page?
    options: ["That it has at least ten images", "That links work, images have alt text and it reads well on a phone", "That it uses every tag"]
    answer: 1
    why: A good page works for everyone. It does not need every tag.
  - q: What should you leave out of a public page?
    options: ["Your home address and phone number", "Your hobbies", "A heading"]
    answer: 0
    why: Anyone in the world can read a public page.
  - q: What file name do most web servers open first?
    options: ["home.txt", "page1.html", "index.html"]
    answer: 2
    why: index.html is the usual name for the first page in a folder.
---

You know enough to build a real page. Read this one, then make it yours.

```html run
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ada Obi | Student developer</title>
  <style>
    body { font-family: system-ui, sans-serif; line-height: 1.6; max-width: 640px; margin: 0 auto; padding: 16px; color: #14213d; }
    img { max-width: 100%; height: auto; border-radius: 12px; }
    table { border-collapse: collapse; }
    th, td { border: 1px solid #ccc; padding: 6px 12px; text-align: left; }
  </style>
</head>
<body>
  <header>
    <h1>Ada Obi</h1>
    <p>Student and future web developer</p>
    <nav><a href="#about">About</a> | <a href="#skills">Skills</a> | <a href="#contact">Contact</a></nav>
  </header>
  <main>
    <section id="about">
      <h2>About me</h2>
      <img src="/img/lagos.svg" alt="Drawing of the Lagos skyline" width="300" height="180">
      <p>I live in Lagos. I am learning to code because I want to <strong>build apps that help small shops</strong>.</p>
    </section>
    <section id="skills">
      <h2>What I am learning</h2>
      <table>
        <tr><th scope="col">Skill</th><th scope="col">Progress</th></tr>
        <tr><td>HTML</td><td>Finished</td></tr>
        <tr><td>CSS</td><td>Starting next</td></tr>
      </table>
      <h3>My goals this year</h3>
      <ol>
        <li>Finish the CSS course</li>
        <li>Build a page for my uncle's shop</li>
      </ol>
    </section>
    <section id="contact">
      <h2>Say hello</h2>
      <form>
        <p><label for="n">Your name</label><br><input id="n" name="name" required></p>
        <p><label for="m">Message</label><br><textarea id="m" name="message" rows="3" required></textarea></p>
        <button>Send</button>
      </form>
    </section>
  </main>
  <footer><p>&copy; 2026 Ada Obi</p></footer>
</body>
</html>
```

## Make it yours

1. Change the name, the words and the goals.
2. Add a section for a hobby, with a list.
3. Add your own picture with good `alt` text.
4. Link to three pages you like.

**Watch out:** This page is for everyone to see. Leave out your home address, phone number, school timetable and passwords.

## Check your work

- Does every picture have `alt` text?
- Does every box in the form have a label?
- Is there one `<h1>`, and are the headings in order?
- Can you use every link and button with only the Tab and Enter keys?
- Paste your code into the free checker at [validator.w3.org](https://validator.w3.org/#validate_by_input). It finds tags you forgot to close.

## Put it online

**GitHub Pages** is free. Save your page as `index.html`, put it in a GitHub repository, then switch on Pages in the repository's settings. Our [Git and GitHub course](../git/index.html) shows you how.

## Where to go next

Your page works, but it is plain. The [CSS course](../css/index.html) will change that.

Well done for finishing the course!
