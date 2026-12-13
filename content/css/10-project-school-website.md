---
title: "Project: A School Website"
summary: Design a complete, responsive home page with a menu, a welcome section, cards and a footer.
quiz:
  - q: Why does this page put its colours in `:root`?
    options: ["It is required", "To change the whole design in one place", "To hide them from visitors"]
    answer: 1
    why: Change one variable and the whole page follows.
  - q: How do the course cards fit any screen without a media query?
    options: ["`repeat(auto-fit, minmax(200px, 1fr))`", "`position: absolute`", "`display: none`"]
    answer: 0
    why: The browser fits as many columns as it can.
  - q: You want it to work on phones. What should you do?
    options: ["Hope for the best", "Make a second website", "Test it at 360px wide and on a real phone"]
    answer: 2
    why: Testing finds problems you cannot see on a big screen.
---

This project uses everything in the course: variables, the box model, flexbox, grid, media queries and transitions.

```html run
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sunrise School</title>
  <style>
    :root { --ink: #14213d; --brand: #0f7f82; --sun: #e8a317; --soft: #f3f6f9; --round: 14px; }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.6; color: var(--ink); }
    .wrap { max-width: 960px; margin: 0 auto; padding: 0 20px; }

    .top { background: var(--ink); }
    .top .wrap { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 20px; padding-block: 14px; }
    .top a { color: white; text-decoration: none; padding: 6px 0; }
    .top a:hover { text-decoration: underline; }
    .logo { font-weight: 800; margin-right: auto; }

    .hero { background: linear-gradient(135deg, #e7f5f5, #fff6e0); padding: 48px 0; }
    .hero h1 { font-size: clamp(1.8rem, 6vw, 3rem); line-height: 1.1; margin: 0 0 12px; }
    .btn { display: inline-block; background: var(--brand); color: white; padding: 12px 22px; border-radius: 99px;
           text-decoration: none; font-weight: 700; transition: transform 0.2s; }
    .btn:hover { transform: translateY(-2px); }

    .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; padding: 24px 0 40px; }
    .card { background: white; border: 1px solid #e3e7ef; border-top: 5px solid var(--sun); border-radius: var(--round); padding: 20px; }
    .card h3 { margin: 0 0 6px; }
    .card p { margin: 0; }

    footer { background: var(--soft); padding: 20px 0; font-size: 0.9rem; }
    :focus-visible { outline: 3px solid var(--sun); outline-offset: 3px; }
    @media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
  </style>
</head>
<body>
  <header class="top"><nav class="wrap">
    <a class="logo" href="#top">Sunrise School</a><a href="#courses">Courses</a><a href="#visit">Visit</a>
  </nav></header>
  <main>
    <section class="hero"><div class="wrap">
      <h1>Learn something new today.</h1>
      <p>Small classes, kind teachers and forty computers.</p>
      <a class="btn" href="#visit">Book a visit</a>
    </div></section>
    <section id="courses" class="wrap">
      <h2>Our courses</h2>
      <div class="cards">
        <article class="card"><h3>Python</h3><p>Your first programs, step by step.</p></article>
        <article class="card"><h3>Web design</h3><p>Build pages like this one.</p></article>
        <article class="card"><h3>Robotics</h3><p>Make machines that move.</p></article>
      </div>
    </section>
  </main>
  <footer id="visit"><div class="wrap">Open Monday to Friday, 8 am to 4 pm.</div></footer>
</body>
</html>
```

## Make it yours

1. Change the three main colours in `:root`. Check that white text is still easy to read on them.
2. Add a fourth and fifth card. Does the grid still look good?
3. Add a section with a picture on the left and text on the right. They should stack on phones.
4. Add a dark version with `prefers-color-scheme: dark`. With variables, you only need to change a few lines.

## Check your work

- Narrow the window to 360px. Does anything spill off the side?
- Can you reach every link with the Tab key, and **see** which one you are on?
- Zoom your browser to 200%. Is everything still readable?

## Where to go next

Your page looks good. Now make it **do** things, with [JavaScript](../js/index.html).

Well done for finishing the course!
