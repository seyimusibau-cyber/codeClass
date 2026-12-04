---
title: Dictionaries and LINQ
summary: Look things up with Dictionary<TKey, TValue>, and filter, sort and summarise data with LINQ.
quiz:
  - q: What does `TryGetValue` do?
    options: ["Crashes if the key is missing", "Returns false instead of crashing when the key is missing", "Adds a key"]
    answer: 1
    why: TryGetValue is the safe way to look up a key that might not exist.
  - q: 'What does `scores.Where(s => s >= 50)` produce?'
    options: ["Only the scores that are 50 or more", "true or false", "The number of scores"]
    answer: 0
    why: Where keeps the items that match the condition.
  - q: Which LINQ method transforms every item?
    options: ["Where", "Select", "Count"]
    answer: 1
    why: Select maps each item to a new value.
---

## Dictionaries

A `Dictionary<TKey, TValue>` stores key-value pairs:

```cs run
var scores = new Dictionary<string, int>
{
    ["Maths"] = 78,
    ["English"] = 64,
};

scores["Physics"] = 85;      // add
scores["English"] = 70;      // change
Console.WriteLine(scores["Maths"]);
Console.WriteLine(scores.Count);

foreach (var (subject, score) in scores)
{
    Console.WriteLine($"{subject}: {score}");
}
```

## Safe lookups

```cs run
var phoneBook = new Dictionary<string, string> { ["Ada"] = "0803 000 0000" };

if (phoneBook.TryGetValue("Bayo", out string? number))
    Console.WriteLine(number);
else
    Console.WriteLine("No number for Bayo");

Console.WriteLine(phoneBook.ContainsKey("Ada"));
```

## Counting

```cs run
string[] answers = { "B", "A", "B", "C", "B", "A" };
var counts = new Dictionary<string, int>();
foreach (string a in answers)
{
    counts[a] = counts.GetValueOrDefault(a) + 1;
}
Console.WriteLine(string.Join(", ", counts.Select(kv => $"{kv.Key}={kv.Value}")));
```

## LINQ: asking questions of your data

**LINQ** (Language Integrated Query) lets you filter, sort and summarise any collection in a few readable lines.

```cs run
int[] scores = { 72, 58, 91, 45, 66 };

var passed = scores.Where(s => s >= 60);
var curved = scores.Select(s => s + 5);
var ordered = scores.OrderByDescending(s => s);

Console.WriteLine(string.Join(", ", passed));
Console.WriteLine(string.Join(", ", curved));
Console.WriteLine(string.Join(", ", ordered));
Console.WriteLine($"{scores.Count(s => s < 50)} below 50, average {scores.Average():F1}");
```

`s => s >= 60` is a **lambda**: a tiny method written inline. Read it as "given `s`, check `s >= 60`".

## LINQ on objects

```cs run
var students = new List<Student>
{
    new("Ada", "SS2", 82),
    new("Bayo", "SS1", 47),
    new("Chika", "SS2", 91),
    new("Dapo", "SS1", 66),
};

var top = students.OrderByDescending(s => s.Score).First();
Console.WriteLine($"Top: {top.Name}");

foreach (var group in students.GroupBy(s => s.ClassName))
{
    Console.WriteLine($"{group.Key}: average {group.Average(s => s.Score):F1}, " +
                      $"best {group.MaxBy(s => s.Score)!.Name}");
}

record Student(string Name, string ClassName, int Score);
```

## Practice

Given a list of students with scores, use LINQ to print the names of everyone who passed (50 or more), sorted alphabetically, and the class average.
