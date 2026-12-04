---
title: If, Else and Match
summary: Make decisions with if, elseif and else, the ternary and null coalescing operators, and match.
quiz:
  - q: In the grade example on this page, which grade does 55 get?
    options: ["A", "B", "C"]
    answer: 2
    why: 55 fails the first two checks and passes $score >= 50.
  - q: What does `$name ?? "Guest"` give when $name is not set?
    options: ["null", "\"Guest\"", "An error"]
    answer: 1
    why: ?? gives the right-hand value when the left is missing or null.
  - q: How does match compare values?
    options: ["Loosely, like ==", "Strictly, like ===", "Only by length"]
    answer: 1
    why: match uses strict comparison, unlike the old switch.
---

## `if`, `elseif`, `else`

```php run
<?php
$score = 64;

if ($score >= 75) {
    $grade = "A";
} elseif ($score >= 60) {
    $grade = "B";
} elseif ($score >= 50) {
    $grade = "C";
} else {
    $grade = "F";
}

echo "A score of $score is grade $grade\n";
```

## The ternary operator

```php run
<?php
$balance = 1500;
echo $balance >= 2000 ? "Enough for data\n" : "Top up first\n";
```

## The null coalescing operator `??`

On websites, values often come from forms that may be missing. `??` gives a default:

```php run
<?php
$form = ["name" => "Tolu"];              // pretend this came from a form

$name = $form["name"] ?? "Guest";
$city = $form["city"] ?? "not given";
echo "Name: $name, city: $city\n";
```

## `match`

`match` (PHP 8) returns a value based on strict comparisons. It is tidier and safer than the old `switch`.

```php run
<?php
$day = "Saturday";

echo match ($day) {
    "Saturday", "Sunday" => "Weekend: time for a coding project!",
    "Friday" => "Almost the weekend.",
    default => "School day.",
}, "\n";

$score = 82;
$grade = match (true) {
    $score >= 75 => "A",
    $score >= 60 => "B",
    $score >= 50 => "C",
    default => "F",
};
echo "Grade $grade\n";
```

`match (true)` is a common trick: each arm is a condition, and the first true one wins.

## Truthy and falsy

These count as false in an `if`: `false`, `0`, `0.0`, `""`, `"0"`, `[]` and `null`.

```php run
<?php
$username = "";
if ($username) {
    echo "Welcome, $username\n";
} else {
    echo "Please enter a username.\n";
}
```

**Watch out:** The string `"0"` counts as false in PHP. If "0" is a valid value (for example a quantity), check with `$value !== ""` instead.

## Practice

Use `match (true)` to print "Hot" above 30 degrees, "Warm" from 20 to 30, and "Cool" below 20.
