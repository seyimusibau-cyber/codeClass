---
title: PHP Introduction
summary: What PHP is, how it builds web pages on the server, and how to run your first script.
quiz:
  - q: Where does PHP code run?
    options: ["In the visitor's browser", "On the web server, before the page is sent", "Only on phones"]
    answer: 1
    why: PHP runs on the server and sends the finished HTML to the browser.
  - q: How does a PHP block start?
    options: ["<php>", "<?php", "#!php"]
    answer: 1
    why: PHP code starts with the opening tag <?php.
  - q: Which famous platform is written in PHP?
    options: ["WordPress", "Excel", "Android"]
    answer: 0
    why: WordPress, which runs a huge share of all websites, is written in PHP.
---

**PHP** is a programming language made for building websites. It runs on the **web server**: when someone visits a page, PHP builds the HTML for that visitor (their name, their orders, today's prices) and sends the finished page to their browser.

PHP powers **WordPress** (a huge share of all websites), **WooCommerce** online shops, and modern applications built with the **Laravel** framework. It is one of the most practical languages to learn if you want to build or maintain real websites for clients.

## Your first PHP script

PHP code lives between `<?php` tags. `echo` sends text to the output. Press **Try it yourself** to run real PHP in your browser.

```php run
<?php
echo "Hello, world!\n";
echo "Welcome to CodeClass\n";
```

`\n` starts a new line. Every statement ends with a semicolon `;`.

```php run
<?php
echo "My name is Ada\n";
echo 10 + 5, "\n";
print "print works too\n";
```

## PHP builds HTML

This is what PHP was invented for. The same script can mix HTML and PHP:

```php run
<?php $visitor = "Kemi"; ?>
<h1>Welcome back, <?= $visitor ?>!</h1>
<p>Today is <?= date("l", strtotime("2026-12-04")) ?>.</p>
```

`<?= ... ?>` is a short way to echo a value inside HTML. The browser never sees the PHP, only the finished HTML.

## Comments

```php run
<?php
// a single-line comment
# also a single-line comment
/* a comment over
   several lines */
echo "Comments are ignored\n";
```

## Running PHP on your computer

1. Install PHP: on Windows or Mac, **Laravel Herd** or **XAMPP** is the easiest way; on Linux, `sudo apt install php`.
2. Save code in a file such as `hello.php` and run it:

```bash
php hello.php
```

3. Or serve a folder as a website and open `http://localhost:8000`:

```bash
php -S localhost:8000
```

**Tip:** You do not need to install anything to follow this course. The "Try it yourself" boxes run real PHP in your browser.

## What's next?

Next you will store values in **variables**, which in PHP always start with a dollar sign.
