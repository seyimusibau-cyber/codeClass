---
title: Loops
summary: Repeat code with for, foreach, while and do-while, and control loops with break and continue.
quiz:
  - q: Which loop is designed for arrays?
    options: ["for", "foreach", "do-while"]
    answer: 1
    why: foreach goes through every element of an array.
  - q: 'In `foreach ($scores as $subject => $score)`, what is $subject?'
    options: ["The value", "The key", "The position count"]
    answer: 1
    why: The variable before => receives each key.
  - q: What does `continue` do?
    options: ["Stops the loop", "Skips to the next round", "Restarts the program"]
    answer: 1
    why: continue skips the rest of this round and moves on.
---

## `for`

```php run
<?php
for ($i = 1; $i <= 5; $i++) {
    echo "Question $i\n";
}
```

## Times tables

```php run
<?php
$n = 7;
for ($i = 1; $i <= 12; $i++) {
    printf("%d x %2d = %3d\n", $n, $i, $n * $i);
}
```

## `foreach`: the loop you will use most

```php run
<?php
$subjects = ["Maths", "English", "Physics"];
foreach ($subjects as $subject) {
    echo "Revising $subject...\n";
}

$scores = ["Maths" => 78, "English" => 64];
foreach ($scores as $subject => $score) {
    echo "$subject: $score\n";
}
```

## `while` and `do-while`

```php run
<?php
$savings = 0;
$weeks = 0;
while ($savings < 10000) {
    $savings += 1500;
    $weeks++;
}
echo "It takes $weeks weeks to save $savings naira.\n";

$attempts = 0;
do {
    $attempts++;
} while ($attempts < 3);
echo "Tried $attempts times\n";
```

## `break` and `continue`

```php run
<?php
foreach ([45, 62, 38, 91, 70] as $score) {
    if ($score > 90) {
        echo "Found a score above 90: $score\n";
        break;
    }
}

for ($i = 1; $i <= 10; $i++) {
    if ($i % 2 !== 0) {
        continue;
    }
    echo $i, " ";
}
echo "\n";
```

## Loops that build HTML

On a real website, a loop often produces a list or table:

```php run
<?php $students = ["Ada" => 82, "Bayo" => 47, "Chika" => 91]; ?>
<table>
<?php foreach ($students as $name => $score): ?>
  <tr><td><?= $name ?></td><td><?= $score ?></td><td><?= $score >= 50 ? "Pass" : "Fail" ?></td></tr>
<?php endforeach; ?>
</table>
```

`foreach (...):` and `endforeach;` is an alternative syntax that reads nicely inside HTML templates.

## Practice

Write FizzBuzz for 1 to 20.
