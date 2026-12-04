---
title: Exceptions and Null Safety
summary: Handle run-time errors with try, catch and finally, throw your own exceptions, and avoid null crashes.
quiz:
  - q: What does `string?` mean?
    options: ["A string that might be null", "A string that is always empty", "A question"]
    answer: 0
    why: The ? marks a type that is allowed to be null.
  - q: What does `name ?? "Guest"` give when name is null?
    options: ["null", "\"Guest\"", "An error"]
    answer: 1
    why: ?? uses the right-hand value when the left is null.
  - q: When does a finally block run?
    options: ["Only if there was an error", "Only if there was no error", "Always"]
    answer: 2
    why: finally always runs, which makes it ideal for clean-up.
---

The compiler catches many mistakes, but some problems only appear while the program runs: bad input, a missing file, a network failure. C# reports these as **exceptions**.

## Catching exceptions

```cs run
string[] inputs = { "42", "forty", "7" };
foreach (string typed in inputs)
{
    try
    {
        int n = int.Parse(typed);
        Console.WriteLine($"{typed} -> {n * 2}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"\"{typed}\" is not a whole number");
    }
}
```

## Several catch blocks and finally

```cs run
static void Divide(int a, int b)
{
    try
    {
        Console.WriteLine(a / b);
    }
    catch (DivideByZeroException e)
    {
        Console.WriteLine($"Problem: {e.Message}");
    }
    finally
    {
        Console.WriteLine("Done");
    }
}

Divide(10, 2);
Divide(10, 0);
```

## Throwing your own exceptions

```cs run
static int SetScore(int score)
{
    if (score < 0 || score > 100)
        throw new ArgumentOutOfRangeException(nameof(score), $"must be 0 to 100, got {score}");
    return score;
}

try
{
    SetScore(150);
}
catch (ArgumentOutOfRangeException e)
{
    Console.WriteLine(e.Message);
}
```

## Null safety

`null` means "no value". Using a null value as if it were real is one of the most common crashes in programming. Modern C# helps: a plain `string` should never be null, and `string?` means "might be null".

```cs run
string? nickname = null;

Console.WriteLine(nickname ?? "Guest");            // ?? : use a default
Console.WriteLine(nickname?.Length);               // ?. : only if not null (prints an empty line)
Console.WriteLine(nickname?.Length ?? 0);

nickname = "Ade";
if (nickname is not null)
{
    Console.WriteLine(nickname.ToUpper());
}
```

The compiler warns you when you might be using a null value. Many teams turn those warnings into errors, so code like this does not build at all. (The first line switches that setting on for a single-file program; in a full project it goes in the `.csproj` file as `<WarningsAsErrors>nullable</WarningsAsErrors>`.)

```cs error
#:property WarningsAsErrors=nullable
string? nickname = null;
Console.WriteLine(nickname.Length);
```

Without that setting, the program would compile with a warning and then crash with a `NullReferenceException` the moment it ran.

**Tip:** Treat nullable warnings as errors in real projects. It removes a whole family of crashes.

## Practice

Write `ParseScore(string text)` that returns an `int?`: the score if the text is a number from 0 to 100, or `null` otherwise. Print the result for `"85"`, `"abc"` and `"150"` using `??` to show "invalid" for nulls.
