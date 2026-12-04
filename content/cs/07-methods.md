---
title: Methods
summary: Write reusable methods with typed parameters and return values, optional parameters, and overloads.
quiz:
  - q: What does `void` mean in a method declaration?
    options: ["The method returns nothing", "The method is empty", "The method is private"]
    answer: 0
    why: void means the method does not return a value.
  - q: 'In `static string Order(int gb = 1)`, what is `= 1`?'
    options: ["A default value used when no argument is passed", "The return value", "A constant"]
    answer: 0
    why: Parameters with = are optional and use that default.
  - q: What is method overloading?
    options: ["Calling a method too often", "Several methods with the same name but different parameters", "A method that calls itself"]
    answer: 1
    why: C# picks the right overload from the arguments you pass.
---

A **method** is a named block of code that does one job. (Other languages call these functions.)

## Writing a method

```cs run
static void Greet(string name)
{
    Console.WriteLine($"Welcome to CodeClass, {name}!");
}

Greet("Femi");
Greet("Zainab");
```

`void` means the method does not give back a value. `static` lets us call it directly from our program; you will meet non-static methods with classes in the next lesson.

## Returning a value

The type before the name says what the method returns:

```cs run
static double Average(int[] scores)
{
    int total = 0;
    foreach (int s in scores) total += s;
    return (double)total / scores.Length;
}

static string GetGrade(double score) => score switch
{
    >= 75 => "A",
    >= 60 => "B",
    >= 50 => "C",
    _ => "F",
};

double avg = Average(new[] { 70, 85, 64 });
Console.WriteLine($"{avg:F1} = grade {GetGrade(avg)}");
```

`=>` is a shortcut for a method whose body is a single expression.

## The compiler checks every call

```cs error
static int Square(int n) => n * n;

string result = Square("five");
```

## Optional and named arguments

```cs run
static string OrderData(int gigabytes = 1, int days = 30) =>
    $"{gigabytes}GB valid for {days} days";

Console.WriteLine(OrderData());
Console.WriteLine(OrderData(5));
Console.WriteLine(OrderData(days: 7, gigabytes: 2));
```

## Overloading

Several methods in a class can share a name if their parameters differ:

```cs run
Console.WriteLine(Report.Describe(82));
Console.WriteLine(Report.Describe("Ada", 82));

static class Report
{
    public static string Describe(int score) => $"Score: {score}";
    public static string Describe(string name, int score) => $"{name} scored {score}";
}
```

**Note:** Methods written at the top level of a single-file program, like the ones above, are *local functions*, and local functions cannot be overloaded. That is why these two live inside a class. You will learn about classes in the next lesson.

## Returning several values with a tuple

```cs run
static (int Low, int High) MinMax(int[] scores) => (scores.Min(), scores.Max());

var (low, high) = MinMax(new[] { 45, 72, 88, 61 });
Console.WriteLine($"{low} to {high}");
```

## Practice

Write `IsEven(int n)` returning a `bool`, and `Describe(string name, int score)` that returns a sentence including the grade from `GetGrade`.
