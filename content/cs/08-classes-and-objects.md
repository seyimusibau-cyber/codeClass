---
title: Classes and Objects
summary: Model real things with classes, properties, constructors and methods, plus records for simple data.
quiz:
  - q: What is an object?
    options: ["A keyword", "A value created from a class, with its own data", "A type of loop"]
    answer: 1
    why: A class is the blueprint; each object is one thing built from it.
  - q: What does `private` mean on a field?
    options: ["Only code inside the class can use it", "Nobody can use it", "It cannot change"]
    answer: 0
    why: private hides the field so other code must go through the class's methods.
  - q: When is a constructor called?
    options: ["When the program ends", "When an object is created with new", "Every time a method runs"]
    answer: 1
    why: The constructor sets up a new object.
---

C# is an **object-oriented** language. A **class** is a blueprint describing some data and the things you can do with it. An **object** is one thing built from that blueprint.

## A first class

```cs run
var ada = new Student("Ada", "SS2");
ada.AddScore(82);
ada.AddScore(74);

var bayo = new Student("Bayo", "SS1");
bayo.AddScore(47);

Console.WriteLine(ada.Summary());
Console.WriteLine(bayo.Summary());

class Student
{
    public string Name { get; }
    public string ClassName { get; set; }
    private readonly List<int> scores = new();

    public Student(string name, string className)   // constructor
    {
        Name = name;
        ClassName = className;
    }

    public void AddScore(int score) => scores.Add(score);

    public double Average => scores.Count == 0 ? 0 : scores.Average();

    public string Summary() => $"{Name} ({ClassName}): average {Average:F1}";
}
```

**Note:** In a single-file program, classes go **after** the top-level code that uses them.

- **Properties** (`Name`, `ClassName`) hold data. `{ get; }` can only be read; `{ get; set; }` can also be changed.
- The **constructor** has the class's name and runs when you write `new Student(...)`.
- `scores` is **private**: code outside the class cannot touch it directly.

## Encapsulation: protecting your data

```cs error
var ada = new Student("Ada");
ada.scores.Add(500);

class Student
{
    public string Name { get; }
    private readonly List<int> scores = new();
    public Student(string name) { Name = name; }
}
```

Because `scores` is private, nobody can sneak in an impossible score of 500. They have to use a method, and the method can check the value.

## Validating in a method

```cs run
var account = new Wallet();
account.Deposit(5000);
Console.WriteLine(account.Withdraw(7000));
Console.WriteLine(account.Withdraw(2000));
Console.WriteLine($"Balance: {account.Balance}");

class Wallet
{
    public decimal Balance { get; private set; }

    public void Deposit(decimal amount)
    {
        if (amount <= 0) throw new ArgumentException("Deposit must be positive");
        Balance += amount;
    }

    public string Withdraw(decimal amount)
    {
        if (amount > Balance) return "Insufficient funds";
        Balance -= amount;
        return $"Withdrew {amount}";
    }
}
```

`private set` means anyone can read `Balance`, but only the class can change it.

## Records: classes for simple data

When a type just holds data, a **record** saves a lot of typing:

```cs run
var q1 = new Question("Physics", "SI unit of force?", "Newton");
var q2 = q1 with { Subject = "Science" };   // copy with one change

Console.WriteLine(q1);
Console.WriteLine(q2.Subject);
Console.WriteLine(q1 == new Question("Physics", "SI unit of force?", "Newton"));

record Question(string Subject, string Text, string Answer);
```

Records print nicely and compare by value: two records with the same data are equal.

## Practice

Write a `BankAccount` class with an owner name, a balance that only the class can change, and `Deposit` and `Withdraw` methods that refuse negative amounts.
