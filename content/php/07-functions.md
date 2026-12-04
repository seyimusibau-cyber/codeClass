---
title: Functions
summary: Write reusable functions with type declarations, default values, named arguments and strict types.
quiz:
  - q: What does `declare(strict_types=1);` do?
    options: ["Makes PHP faster", "Stops PHP silently converting argument types", "Turns off errors"]
    answer: 1
    why: With strict types, passing "5" to an int parameter is an error instead of a silent conversion.
  - q: 'What does `: string` after the brackets mean?'
    options: ["The function returns a string", "The function takes a string", "The function is named string"]
    answer: 0
    why: The return type comes after the parameter list.
  - q: 'In `function order(int $gb = 1)`, what is `= 1`?'
    options: ["A default value", "The return value", "A constant"]
    answer: 0
    why: Parameters with a default are optional.
---

## Writing a function

```php run
<?php
function greet(string $name): void
{
    echo "Welcome to CodeClass, $name!\n";
}

greet("Femi");
greet("Zainab");
```

`string $name` says the parameter must be a string. `: void` says the function returns nothing.

## Returning values

```php run
<?php
function average(array $scores): float
{
    return array_sum($scores) / count($scores);
}

function getGrade(float $score): string
{
    return match (true) {
        $score >= 75 => "A",
        $score >= 60 => "B",
        $score >= 50 => "C",
        default => "F",
    };
}

$avg = average([70, 85, 64]);
echo round($avg, 1), " = grade ", getGrade($avg), "\n";
```

## Strict types catch mistakes

Without strict types, PHP would quietly turn `"five"` into something. With them, it refuses:

```php run
<?php
declare(strict_types=1);

function square(int $n): int
{
    return $n * $n;
}

echo square(5), "\n";

try {
    echo square("5"), "\n";
} catch (TypeError $e) {
    echo "TypeError: ", $e->getMessage(), "\n";
}
```

**Tip:** Start every PHP file with `declare(strict_types=1);`. It makes PHP behave more like a strict language and catches a whole class of bugs.

## Default values and named arguments

```php run
<?php
function orderData(int $gigabytes = 1, int $days = 30): string
{
    return "{$gigabytes}GB valid for $days days";
}

echo orderData(), "\n";
echo orderData(5), "\n";
echo orderData(days: 7, gigabytes: 2), "\n";
```

## Nullable types

```php run
<?php
function findPhone(string $name): ?string   // ?string = a string or null
{
    $book = ["Ada" => "0803 000 0000"];
    return $book[$name] ?? null;
}

echo findPhone("Ada") ?? "unknown", "\n";
echo findPhone("Bayo") ?? "unknown", "\n";
```

## Scope

Variables outside a function are not visible inside it. Pass what the function needs as arguments:

```php run
<?php
$rate = 1500;

function toNaira(float $dollars, float $rate): float
{
    return $dollars * $rate;
}

echo toNaira(20, $rate), "\n";
```

## Practice

Write `isEven(int $n): bool` and `describe(string $name, int $score): string` that returns a sentence with the grade from `getGrade`.
