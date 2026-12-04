---
title: Arrays
summary: Store lists and key-value data in arrays, change them, sort them, and transform them with array functions.
quiz:
  - q: How do you add an item to the end of an array?
    options: ["$list[] = $item;", "$list.push($item);", "add($list, $item);"]
    answer: 0
    why: Empty square brackets append to the array.
  - q: What is an associative array?
    options: ["An array with string keys, like a dictionary", "An array of numbers only", "An array that cannot change"]
    answer: 0
    why: Associative arrays map named keys to values.
  - q: What does `array_filter` do?
    options: ["Sorts an array", "Keeps only the items that pass a test", "Counts items"]
    answer: 1
    why: array_filter keeps the items where your function returns true.
---

PHP's **array** does two jobs: an ordered list, and a set of named key-value pairs.

## Indexed arrays (lists)

```php run
<?php
$subjects = ["Maths", "English", "Physics"];
echo $subjects[0], "\n";
echo $subjects[count($subjects) - 1], "\n";
echo count($subjects), "\n";

$subjects[] = "Chemistry";   // add to the end
print_r($subjects);
```

`print_r()` prints a whole array in a readable way.

## Associative arrays

```php run
<?php
$student = [
    "name" => "Ifeoma",
    "age" => 15,
    "class" => "SS2",
];
echo $student["name"], "\n";

$student["age"] = 16;             // change
$student["school"] = "Kings";     // add
unset($student["class"]);         // remove
print_r($student);

var_dump(isset($student["phone"]));
echo $student["phone"] ?? "no phone", "\n";
```

## Adding and removing

```php run
<?php
$queue = ["Tobi", "Musa"];
array_push($queue, "Grace");
array_unshift($queue, "Ibrahim");  // add to the start
$served = array_shift($queue);     // remove from the start
echo "Served: $served\n";
echo implode(", ", $queue), "\n";
var_dump(in_array("Musa", $queue));
```

## Sorting

```php run
<?php
$scores = [40, 100, 7, 63];
sort($scores);
echo implode(", ", $scores), "\n";
rsort($scores);
echo implode(", ", $scores), "\n";

$results = ["Ada" => 82, "Bayo" => 47, "Chika" => 91];
arsort($results);                   // sort by value, keep the keys
print_r($results);
```

## Useful array functions

```php run
<?php
$scores = [72, 58, 91, 45, 66];
echo max($scores), " ", min($scores), " ", array_sum($scores), "\n";
echo round(array_sum($scores) / count($scores), 1), "\n";

$curved = array_map(fn($s) => $s + 5, $scores);
$passed = array_filter($scores, fn($s) => $s >= 60);
echo implode(", ", $curved), "\n";
echo implode(", ", $passed), "\n";
```

`fn($s) => $s + 5` is an **arrow function**: a tiny function written inline.

## Arrays of arrays

Rows from a database usually look like this:

```php run
<?php
$classList = [
    ["name" => "Ada", "score" => 82],
    ["name" => "Bayo", "score" => 47],
    ["name" => "Chika", "score" => 91],
];

foreach ($classList as $s) {
    $status = $s["score"] >= 50 ? "pass" : "fail";
    printf("%-6s %3d  %s\n", $s["name"], $s["score"], $status);
}

usort($classList, fn($a, $b) => $b["score"] <=> $a["score"]);
echo "Top: ", $classList[0]["name"], "\n";
echo implode(", ", array_column($classList, "name")), "\n";
```

`<=>` (the "spaceship" operator) compares two values for sorting.

## Practice

Make an associative array of five subjects and scores. Print each with pass or fail, then print the subject with the highest score.
