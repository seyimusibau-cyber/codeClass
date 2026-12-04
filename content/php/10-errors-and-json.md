---
title: Errors, Exceptions and JSON
summary: Handle problems with try, catch and finally, throw your own exceptions, and read and write JSON.
quiz:
  - q: Which function turns a PHP array into a JSON string?
    options: ["json_encode", "json_decode", "serialize"]
    answer: 0
    why: json_encode produces JSON text from PHP values.
  - q: What does `json_decode($text, true)` return?
    options: ["An object", "An associative array", "A string"]
    answer: 1
    why: The true argument asks for arrays instead of objects.
  - q: When does finally run?
    options: ["Only after an error", "Only without an error", "Always"]
    answer: 2
    why: finally always runs, which is useful for clean-up.
---

## Catching exceptions

```php run
<?php
function divide(int $a, int $b): float
{
    return intdiv($a, $b);
}

foreach ([[10, 2], [10, 0]] as [$a, $b]) {
    try {
        echo divide($a, $b), "\n";
    } catch (DivisionByZeroError $e) {
        echo "Problem: ", $e->getMessage(), "\n";
    } finally {
        echo "Done with $a / $b\n";
    }
}
```

## Throwing your own

```php run
<?php
function setScore(int $score): int
{
    if ($score < 0 || $score > 100) {
        throw new RangeException("Score must be 0 to 100, got $score");
    }
    return $score;
}

try {
    setScore(150);
} catch (RangeException $e) {
    echo $e->getMessage(), "\n";
}
```

## Custom exception classes

```php run
<?php
class InsufficientFundsException extends Exception {}

function withdraw(float $balance, float $amount): float
{
    if ($amount > $balance) {
        throw new InsufficientFundsException("Need $amount, have $balance");
    }
    return $balance - $amount;
}

try {
    withdraw(1000, 5000);
} catch (InsufficientFundsException $e) {
    echo "Declined: ", $e->getMessage(), "\n";
}
```

## JSON

**JSON** is the text format websites and apps use to send data to each other. PHP reads and writes it easily:

```php run
<?php
$question = [
    "subject" => "Physics",
    "text" => "What is the SI unit of force?",
    "options" => ["Joule", "Newton", "Watt", "Pascal"],
];

echo json_encode($question), "\n\n";
echo json_encode($question, JSON_PRETTY_PRINT), "\n";
```

```php run
<?php
$text = '{"name": "Ada", "scores": [82, 74, 91]}';
$data = json_decode($text, true);
echo $data["name"], " averaged ", round(array_sum($data["scores"]) / count($data["scores"]), 1), "\n";

try {
    json_decode("{not json", true, flags: JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    echo "Bad JSON: ", $e->getMessage(), "\n";
}
```

## A tiny JSON API

A PHP file that returns JSON is all an API needs. Saved as `api.php` and served with `php -S localhost:8000`:

```php
<?php
header("Content-Type: application/json");

$questions = [
    ["id" => 1, "subject" => "Physics", "text" => "What is the SI unit of force?"],
    ["id" => 2, "subject" => "Biology", "text" => "Which organelle is the powerhouse of the cell?"],
];

$id = (int) ($_GET["id"] ?? 0);
$found = array_values(array_filter($questions, fn($q) => $q["id"] === $id));

echo json_encode($found[0] ?? ["error" => "not found"]);
```

Visit `http://localhost:8000/api.php?id=1` and you get the question as JSON.

## Practice

Write an array of three students with scores, convert it to pretty JSON, then decode the JSON again and print the name of the top student.
