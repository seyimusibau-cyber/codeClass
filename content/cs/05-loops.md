---
title: Loops
summary: Repeat code with for, foreach, while and do-while, and control loops with break and continue.
quiz:
  - q: Which loop is best for going through every item in a list?
    options: ["for", "foreach", "do-while"]
    answer: 1
    why: foreach hands you each item in turn, with no index to manage.
  - q: How many times does `for (int i = 0; i < 3; i++)` run?
    options: ["2", "3", "4"]
    answer: 1
    why: i is 0, 1 and 2, then i < 3 is false.
  - q: What is special about do-while?
    options: ["It never runs", "It always runs at least once", "It runs forever"]
    answer: 1
    why: The condition is checked at the end, so the body runs at least once.
---

## The `for` loop

```cs run
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine($"Question {i}");
}
```

The three parts are: start (`int i = 1`), keep going while (`i <= 5`), and after each round (`i++`).

## Times tables

```cs run
int n = 7;
for (int i = 1; i <= 12; i++)
{
    Console.WriteLine($"{n} x {i,2} = {n * i,3}");
}
```

## `foreach`: every item in a collection

```cs run
string[] subjects = { "Maths", "English", "Physics" };
foreach (string subject in subjects)
{
    Console.WriteLine($"Revising {subject}...");
}
```

## `while`

```cs run
decimal savings = 0;
int weeks = 0;
while (savings < 10000)
{
    savings += 1500;
    weeks++;
}
Console.WriteLine($"It takes {weeks} weeks to save {savings} naira.");
```

## `do-while`: runs at least once

```cs run
int attempts = 0;
do
{
    attempts++;
    Console.WriteLine($"Attempt {attempts}");
} while (attempts < 3);
```

## `break` and `continue`

```cs run
int[] scores = { 45, 62, 38, 91, 70 };
foreach (int score in scores)
{
    if (score > 90)
    {
        Console.WriteLine($"Found a score above 90: {score}");
        break;
    }
}

for (int i = 1; i <= 10; i++)
{
    if (i % 2 != 0) continue;   // skip odd numbers
    Console.Write($"{i} ");
}
Console.WriteLine();
```

**Watch out:** A `while` loop whose condition never becomes false runs forever. Make sure something inside the loop moves it towards the end.

## Practice

Write FizzBuzz for 1 to 20: print "Fizz" for multiples of 3, "Buzz" for multiples of 5, and "FizzBuzz" for both.
