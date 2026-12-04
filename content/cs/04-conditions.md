---
title: 'If, Else and Switch'
summary: 'Make decisions with if and else, the conditional operator, and switch expressions.'
quiz:
  - q: 'In the grade example on this page, which grade does 55 get?'
    options: ["A", "B", "C"]
    answer: 2
    why: '55 fails the first two checks and passes score >= 50.'
  - q: 'What does `x > 5 ? "big" : "small"` give when x is 3?'
    options: ["\"big\"", "\"small\"", "An error"]
    answer: 1
    why: 'The condition is false, so the value after the colon is used.'
  - q: 'In a switch expression, what does `_` match?'
    options: ["Nothing", "Anything not matched above", "Only null"]
    answer: 1
    why: '_ is the discard pattern, the catch-all case.'
---

## `if`, `else if`, `else`

The condition goes in brackets, and the code to run goes in braces.

```cs run
int score = 64;
string grade;

if (score >= 75)
{
    grade = "A";
}
else if (score >= 60)
{
    grade = "B";
}
else if (score >= 50)
{
    grade = "C";
}
else
{
    grade = "F";
}

Console.WriteLine($"A score of {score} is grade {grade}");
```

## Conditions must be `bool`

In some languages any value can be a condition. C# only accepts `true` or `false`, which prevents a classic bug:

```cs error
int score = 64;
if (score = 50)
{
    Console.WriteLine("Exactly fifty");
}
```

The programmer meant `==`. C# refuses to compile it instead of quietly doing the wrong thing.

## The conditional operator `? :`

```cs run
decimal balance = 1500m;
string message = balance >= 2000m ? "Enough for data" : "Top up first";
Console.WriteLine(message);
```

## Switch expressions

A **switch expression** picks a value based on patterns. It is one of modern C#'s neatest features.

```cs run
string day = "Saturday";

string plan = day switch
{
    "Saturday" or "Sunday" => "Weekend: time for a coding project!",
    "Friday" => "Almost the weekend.",
    _ => "School day.",
};
Console.WriteLine(plan);

int score = 82;
string grade = score switch
{
    >= 75 => "A",
    >= 60 => "B",
    >= 50 => "C",
    _ => "F",
};
Console.WriteLine(grade);
```

## The classic `switch` statement

```cs run
int month = 12;
switch (month)
{
    case 12:
    case 1:
        Console.WriteLine("Harmattan season");
        break;
    case 6:
        Console.WriteLine("Rainy season");
        break;
    default:
        Console.WriteLine("Some other month");
        break;
}
```

## Practice

Use a switch expression to turn a temperature into "Hot" (above 30), "Warm" (20 to 30) or "Cool" (below 20).
