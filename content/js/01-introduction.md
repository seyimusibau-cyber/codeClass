---
title: JavaScript Introduction
summary: What JavaScript is, where it runs, and how to write your very first line of code.
quiz:
  - q: Where can JavaScript run?
    options: ["Only inside web browsers", "Only on servers", "In browsers, on servers (with Node.js) and on many other devices"]
    answer: 2
    why: JavaScript started in the browser, but Node.js lets it run on computers and servers too.
  - q: What does `console.log()` do?
    options: ["Saves a file", "Prints a value so you can see it", "Creates a variable"]
    answer: 1
    why: console.log prints whatever you give it to the console (the output area).
  - q: Is JavaScript the same language as Java?
    options: ["Yes, JavaScript is a short name for Java", "No, they are different languages with a similar name"]
    answer: 1
    why: The names are similar for historical marketing reasons, but they are completely different languages.
---

**JavaScript** is the programming language of the web. Every time a website reacts when you click a button, shows a pop-up, updates without reloading, or plays a game in your browser, JavaScript is usually doing the work.

It is one of the most popular programming languages in the world, and it is a great first language because you can start with nothing more than a web browser.

## What can JavaScript do?

- Make web pages interactive: buttons, menus, forms, games
- Build complete apps that run in the browser, like WhatsApp Web or Google Docs
- Run on servers with **Node.js**, powering the "back end" of websites and apps
- Build mobile and desktop apps

## Your first line of JavaScript

Every lesson on this site has examples you can run. Press **Try it yourself** under the example below, then press **Run**.

```js run
console.log("Hello, world!");
```

`console.log()` prints whatever you put inside the brackets. Programmers use it all the time to see what their code is doing. The text inside the quote marks is called a **string**.

Now try changing the message to your own name and running it again.

```js run
console.log("My name is Ada and I am learning JavaScript");
console.log(2 + 3);
```

Notice that `2 + 3` was worked out for you: JavaScript printed `5`, not `2 + 3`. Numbers do not need quote marks.

## Where do you write JavaScript?

You have three easy options:

1. **On this website.** Every "Try it yourself" box is a real JavaScript editor.
2. **In your browser's console.** On a computer, press `F12` (or right-click a page and choose *Inspect*), then open the **Console** tab. Type `console.log("hi")` and press Enter.
3. **On your computer with Node.js.** Install Node.js from nodejs.org, save your code in a file such as `hello.js`, and run it in a terminal:

```bash
node hello.js
```

**Tip:** You do not need to install anything to follow this course. Everything works in the Try it yourself boxes.

## JavaScript is not Java

The names are confusing, but **JavaScript and Java are different languages**. JavaScript was given its name in 1995 because Java was popular at the time. Think of it like "car" and "carpet": similar letters, very different things.

## What's next?

In the next lesson you will learn how to print different kinds of output and how to leave notes in your code with comments.
