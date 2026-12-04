---
title: Variables and Data Types
summary: Create variables with $, meet strings, integers, floats, booleans and null, and convert between types.
quiz:
  - q: How do PHP variable names start?
    options: ["With @", "With $", "With #"]
    answer: 1
    why: Every PHP variable starts with a dollar sign.
  - q: 'What is the difference between "Hi $name" and ''Hi $name''?'
    options: ["No difference", "Double quotes insert the variable's value; single quotes do not", "Single quotes are faster and insert the value"]
    answer: 1
    why: Only double-quoted strings replace variables with their values.
  - q: What does `var_dump(3.5)` show?
    options: ["float(3.5)", "int(3)", "string(3.5)"]
    answer: 0
    why: var_dump shows the type and the value.
---

## Variables

A variable starts with `$`. You create it by giving it a value.

```php run
<?php
$name = "Chinedu";
$age = 16;
$height = 1.72;
$isStudent = true;

echo "$name is $age years old and $height m tall\n";
```

Variable names are case-sensitive: `$age` and `$Age` are different.

## Double quotes and single quotes

```php run
<?php
$name = "Kemi";
echo "Hello $name\n";       // double quotes: variables are replaced
echo 'Hello $name' . "\n";  // single quotes: printed exactly as written
echo "Hello {$name}!\n";    // braces make it clear where the name ends
```

The dot `.` joins strings together.

## The basic types

| Type | Example |
|---|---|
| string | `"Hello"` |
| int | `42` |
| float | `3.75` |
| bool | `true`, `false` |
| null | `null` (no value) |
| array | `[1, 2, 3]` (its own lesson) |

`var_dump()` shows a value's type, which is very useful when debugging:

```php run
<?php
var_dump("Ngozi");
var_dump(17);
var_dump(98.5);
var_dump(true);
var_dump(null);
```

## Converting types

PHP converts some values for you automatically, which can surprise you:

```php run
<?php
$typed = "42";               // form input always arrives as text
var_dump($typed + 8);        // PHP turns "42" into a number
var_dump($typed . 8);        // . joins as text
var_dump((int) "15 apples"); // a cast takes the number from the start
var_dump((string) 2500);
var_dump(intval("abc"));
```

## Strict types

Add `declare(strict_types=1);` at the top of a file and PHP stops converting types silently when you call functions. Most modern PHP code does this. You will see it in the Functions lesson.

## Constants

```php run
<?php
const VAT_RATE = 0.075;
$price = 10000;
echo "VAT: " . $price * VAT_RATE . "\n";
```

## Practice

Create variables for a product name, price and quantity, then echo a sentence with the total cost using a double-quoted string.
