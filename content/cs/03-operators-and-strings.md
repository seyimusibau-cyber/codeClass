---
title: Operators and Strings
summary: Do arithmetic (and watch out for integer division), compare values, and work with strings.
quiz:
  - q: What is `7 / 2` in C# when both are ints?
    options: ["3.5", "3", "4"]
    answer: 1
    why: Dividing two ints gives an int; the decimal part is dropped.
  - q: Which operator means "and"?
    options: ["&&", "and", "||"]
    answer: 0
    why: "&& means and, || means or, ! means not."
  - q: What does `"Lagos".ToUpper()` return?
    options: ["\"LAGOS\"", "\"lagos\"", "\"Lagos\""]
    answer: 0
    why: ToUpper returns a new string in capitals.
---

## Arithmetic

```cs run
int price = 1200, quantity = 3;
Console.WriteLine(price * quantity);
Console.WriteLine(50 / 12);    // int / int = int
Console.WriteLine(50 % 12);    // remainder
Console.WriteLine(50 / 12.0);  // one double makes the result a double
Console.WriteLine(Math.Pow(2, 10));
```

**Watch out:** `7 / 2` is `3` in C#, not `3.5`, because both numbers are ints. Make one of them a `double` (`7 / 2.0`) to get decimals.

## Shortcuts

```cs run
int balance = 5000;
balance += 1500;
balance -= 2000;
balance++;          // add 1
Console.WriteLine(balance);
```

## Comparison and logic

```cs run
int score = 68;
bool hasConsent = true;
Console.WriteLine(score >= 50);
Console.WriteLine(score == 68);
Console.WriteLine(score != 68);
Console.WriteLine(score >= 60 && score < 70);
Console.WriteLine(score >= 70 || hasConsent);
Console.WriteLine(!hasConsent);
```

## Strings

```cs run
string text = "  C# is Fun  ";
Console.WriteLine(text.Trim());
Console.WriteLine(text.ToUpper());
Console.WriteLine(text.Trim().Length);
Console.WriteLine(text.Contains("Fun"));
Console.WriteLine(text.Trim().Replace("Fun", "Powerful"));
Console.WriteLine(text.Trim()[0]);          // first character
Console.WriteLine(text.Trim().Substring(0, 2));
```

## Formatting numbers

```cs run
decimal total = 10500m;
double average = 67.456;
Console.WriteLine($"Total: {total:N2} naira");
Console.WriteLine($"Average: {average:F1}");
Console.WriteLine($"Pass rate: {0.825:P0}");
Console.WriteLine($"|{"Ada",-8}|{82,4}|");   // pad left/right for tables
```

## Splitting and joining

```cs run
string subjects = "Maths,English,Biology";
string[] parts = subjects.Split(',');
Console.WriteLine(parts.Length);
Console.WriteLine(string.Join(" | ", parts));
```

## Practice

Three test scores are 45, 72 and 88. Print the total, the average as a `double` with one decimal place (watch out for integer division!), and whether the average is at least 60.
