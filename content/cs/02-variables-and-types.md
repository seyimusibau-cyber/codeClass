---
title: Variables and Types
summary: Declare typed variables, use var, meet int, double, decimal, bool, char and string, and convert between them.
quiz:
  - q: Which type should you use for money?
    options: ["double", "decimal", "int"]
    answer: 1
    why: decimal stores base-10 values exactly, so money adds up correctly.
  - q: What does `var` do?
    options: ["Makes a variable that can hold any type later", "Lets the compiler work out the type from the value", "Makes a constant"]
    answer: 1
    why: var is still strongly typed. The compiler infers the type once and it never changes.
  - q: What does `int.Parse("42")` give?
    options: ["The text \"42\"", "The number 42", "An error"]
    answer: 1
    why: int.Parse turns text into an int.
---

In C#, every variable has a **type**, and it can only ever hold values of that type.

```cs run
string name = "Chinedu";
int age = 16;
double height = 1.72;
bool isStudent = true;
char grade = 'A';

Console.WriteLine($"{name} is {age}, {height}m tall, student: {isStudent}, grade {grade}");
```

`$"..."` is an **interpolated string**: values inside `{ }` are dropped into the text.

## The common types

| Type | Example | Used for |
|---|---|---|
| `int` | `42` | whole numbers |
| `double` | `3.75` | decimal numbers in science and maths |
| `decimal` | `2500.50m` | money (note the `m`) |
| `bool` | `true`, `false` | yes/no |
| `char` | `'A'` | a single character (single quotes) |
| `string` | `"Hello"` | text (double quotes) |

## Types are enforced

Put the wrong kind of value in a variable and the program will not compile:

```cs error
int age = 16;
age = "seventeen";
```

## `var`: let the compiler work out the type

```cs run
var city = "Ibadan";   // the compiler sees a string
var count = 3;         // an int
Console.WriteLine(city.GetType().Name);
Console.WriteLine(count.GetType().Name);
```

**Note:** `var` is not "any type". Once `city` is a string, it stays a string forever.

## Constants

```cs error
const double VatRate = 0.075;
VatRate = 0.1;
```

## Why `decimal` for money?

`double` stores numbers in binary, so some decimals cannot be stored exactly:

```cs run
double a = 0.1 + 0.2;
decimal b = 0.1m + 0.2m;
Console.WriteLine(a == 0.3);
Console.WriteLine(b == 0.3m);
Console.WriteLine(a);
```

## Converting between types

```cs run
string typed = "42";
int number = int.Parse(typed);
Console.WriteLine(number + 8);

double average = 67.8;
int whole = (int)average;          // a cast cuts off the decimals
Console.WriteLine(whole);

Console.WriteLine(Math.Round(average));
Console.WriteLine(number.ToString() + "!");

bool ok = int.TryParse("forty", out int result);  // safe: no crash on bad text
Console.WriteLine($"{ok} {result}");
```

**Tip:** Use `int.TryParse` for anything a user typed. It returns `false` instead of crashing when the text is not a number.

## Practice

Store a product name, a `decimal` price and an `int` quantity. Print a line like `3 x Textbook = 10500.00 naira` using an interpolated string. (Hint: `{total:F2}` shows two decimal places.)
