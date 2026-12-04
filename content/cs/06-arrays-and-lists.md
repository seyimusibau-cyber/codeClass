---
title: Arrays and Lists
summary: Store collections in fixed-size arrays and growable List<T>, and sort, search and loop over them.
quiz:
  - q: What is the main difference between an array and a List<T>?
    options: ["Arrays can only hold strings", "A List can grow and shrink; an array's size is fixed", "Lists cannot be looped over"]
    answer: 1
    why: Arrays have a fixed length. List<T> grows when you Add.
  - q: What does `List<int>` mean?
    options: ["A list that can only hold ints", "A list of any type", "A list with one item"]
    answer: 0
    why: The type in angle brackets says what the list holds.
  - q: Which property gives the number of items in a List?
    options: ["Length", "Count", "Size"]
    answer: 1
    why: Lists use Count; arrays use Length.
---

## Arrays

An **array** holds a fixed number of values of one type.

```cs run
int[] scores = { 72, 58, 91 };
string[] subjects = new string[3];   // 3 empty slots
subjects[0] = "Maths";
subjects[1] = "English";
subjects[2] = "Physics";

Console.WriteLine(scores[0]);
Console.WriteLine(subjects[^1]);     // ^1 = last item
Console.WriteLine(scores.Length);
```

Going past the end is an error at run time:

```cs run
int[] scores = { 72, 58, 91 };
try
{
    Console.WriteLine(scores[5]);
}
catch (IndexOutOfRangeException e)
{
    Console.WriteLine(e.Message);
}
```

(You will learn `try` and `catch` properly in a later lesson.)

## `List<T>`: a collection that grows

```cs run
List<string> queue = new() { "Tobi", "Musa" };

queue.Add("Grace");
queue.Insert(0, "Ibrahim");
Console.WriteLine(string.Join(", ", queue));

queue.Remove("Musa");
queue.RemoveAt(0);
Console.WriteLine(string.Join(", ", queue));
Console.WriteLine($"{queue.Count} people waiting");
Console.WriteLine(queue.Contains("Grace"));
```

The `<string>` part says the list only holds strings. The compiler stops you adding anything else:

```cs error
List<string> names = new();
names.Add(42);
```

## Sorting and searching

```cs run
List<int> scores = new() { 40, 100, 7, 63 };
scores.Sort();
Console.WriteLine(string.Join(", ", scores));
scores.Reverse();
Console.WriteLine(string.Join(", ", scores));
Console.WriteLine(scores.IndexOf(63));
Console.WriteLine($"Max {scores.Max()}, min {scores.Min()}, average {scores.Average():F1}");
```

## Looping

```cs run
List<int> scores = new() { 72, 58, 91, 45 };
int total = 0;
foreach (int s in scores)
{
    total += s;
}
Console.WriteLine($"Total {total}");

for (int i = 0; i < scores.Count; i++)
{
    Console.WriteLine($"Test {i + 1}: {scores[i]}");
}
```

## Practice

Make a `List<int>` of five scores. Add a sixth, remove the lowest, and print the remaining scores in order from highest to lowest.
