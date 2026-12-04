---
title: Operators and Strings
summary: Do maths, compare values safely with ===, and work with text using PHP's string functions.
quiz:
  - q: Why use `===` instead of `==`?
    options: ["It is shorter", "It checks the type as well as the value", "It assigns a value"]
    answer: 1
    why: === is strict. "1" === 1 is false, which avoids surprises.
  - q: Which operator joins two strings?
    options: ["+", ".", "&"]
    answer: 1
    why: In PHP the dot joins strings. + is only for numbers.
  - q: What does `strtoupper("lagos")` return?
    options: ["\"Lagos\"", "\"LAGOS\"", "\"lagos\""]
    answer: 1
    why: strtoupper returns the string in capitals.
---

## Arithmetic

```php run
<?php
$price = 1200;
$quantity = 3;
echo $price * $quantity, "\n";
echo 7 / 2, "\n";          // division gives a float when needed
echo intdiv(50, 12), "\n"; // whole-number division
echo 50 % 12, "\n";        // remainder
echo 2 ** 10, "\n";        // power
echo round(67.456, 1), "\n";
```

## Shortcuts

```php run
<?php
$balance = 5000;
$balance += 1500;
$balance -= 2000;
$balance++;
echo $balance, "\n";
```

## Comparison: always prefer `===`

`==` compares values after converting types, which can give strange results. `===` also checks that the types match.

```php run
<?php
var_dump("1" == 1);    // true: "1" is converted to a number
var_dump("1" === 1);   // false: a string is not an int
var_dump(68 >= 50);
var_dump(68 !== 68);
var_dump(0 == "a");    // false in PHP 8 (true in old PHP versions!)
```

**Remember:** Use `===` and `!==` by default. Fewer surprises means fewer bugs.

## Logic

```php run
<?php
$age = 17;
$hasConsent = true;
var_dump($age >= 18 || $hasConsent);
var_dump($age >= 18 && $hasConsent);
var_dump(!$hasConsent);
```

## Working with strings

PHP has a big library of string functions:

```php run
<?php
$text = "  PHP is Fun  ";
echo trim($text), "\n";
echo strtoupper($text), "\n";
echo strlen(trim($text)), "\n";
echo str_replace("Fun", "Powerful", trim($text)), "\n";
var_dump(str_contains($text, "Fun"));
echo substr(trim($text), 0, 3), "\n";
echo ucwords("amina bello"), "\n";
```

## Formatting numbers

```php run
<?php
$total = 1250000.5;
echo number_format($total), "\n";
echo number_format($total, 2), "\n";
printf("Average: %.1f%%\n", 67.456);
printf("|%-8s|%4d|\n", "Ada", 82);
```

## Splitting and joining

```php run
<?php
$parts = explode(",", "Maths,English,Biology");
echo count($parts), "\n";
echo implode(" | ", $parts), "\n";
```

## Practice

Store a full name in lower case. Print it with each word capitalised, print its length, and print just the first name using `explode()`.
