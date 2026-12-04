---
title: "Project: Exam Practice Quiz"
summary: Combine records, lists, methods, LINQ and switch expressions into a quiz that marks answers and scores each subject.
quiz:
  - q: Why is Question a record rather than a class?
    options: ["Records are faster", "It only holds data, and records give us printing and equality for free", "Classes cannot have properties"]
    answer: 1
    why: A record is the right fit for simple, unchanging data.
  - q: Which LINQ method groups results by subject?
    options: ["Where", "GroupBy", "OrderBy"]
    answer: 1
    why: GroupBy collects items that share a key.
---

Time to put the course together: a quiz program that marks a student's answers for exam practice (WAEC, JAMB or university exams), shows corrections, gives a grade and breaks the score down by subject.

## The complete program

```cs run
var questions = new List<Question>
{
    new(Subject.Mathematics, "Simplify 2^3 x 2^2", ["2^5", "2^6", "4^5", "2^1"], 0),
    new(Subject.Biology, "Which organelle is the powerhouse of the cell?", ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], 2),
    new(Subject.Physics, "What is the SI unit of force?", ["Joule", "Newton", "Watt", "Pascal"], 1),
    new(Subject.Mathematics, "What is 15% of 200?", ["15", "20", "30", "45"], 2),
    new(Subject.English, "Choose the correctly spelt word.", ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], 1),
};

int[] studentChoices = { 0, 2, 3, 2, 0 };

var results = questions.Zip(studentChoices, (q, c) => new Result(q, c)).ToList();

foreach (var r in results.Where(r => !r.Correct))
{
    Console.WriteLine($"Wrong: {r.Question.Text}");
    Console.WriteLine($"  You chose \"{r.Question.Options[r.Choice]}\", the answer is \"{r.Question.Options[r.Question.Answer]}\"");
}

int score = results.Count(r => r.Correct);
int percent = (int)Math.Round(score * 100.0 / results.Count);
Console.WriteLine($"\nScore: {score}/{results.Count} ({percent}%), Grade {GetGrade(percent)}");

Console.WriteLine("\nBy subject:");
foreach (var g in results.GroupBy(r => r.Question.Subject))
{
    Console.WriteLine($"  {g.Key,-12} {g.Count(r => r.Correct)}/{g.Count()}");
}

static string GetGrade(int percent) => percent switch
{
    >= 75 => "A",
    >= 60 => "B",
    >= 50 => "C",
    _ => "F",
};

enum Subject { Mathematics, English, Biology, Physics, Chemistry }

record Question(Subject Subject, string Text, string[] Options, int Answer);

record Result(Question Question, int Choice)
{
    public bool Correct => Question.Answer == Choice;
}
```

## How it works

1. **`enum Subject`** lists the allowed subjects. A typo like `Subject.Physic` will not compile, so a question can never end up in a misspelt subject.
2. **`record Question`** holds each question's data. `["2^5", ...]` is a collection expression that creates the array.
3. **`record Result`** pairs a question with the student's choice, and its `Correct` property works out whether they were right.
4. **`Zip`** walks the questions and choices together, one pair at a time.
5. **LINQ** does the reporting: `Where` finds wrong answers, `Count` totals the right ones, `GroupBy` splits them by subject.
6. The **switch expression** turns a percentage into a grade.

## Make it your own

1. Add ten real questions from a past paper.
2. Add a `Year` property to `Question` and print it with each correction.
3. Make it interactive: use `Console.ReadLine()` to ask each question and `int.TryParse` to read the answer safely.
4. Combine it with the previous lesson: serve the questions from your ASP.NET Core API.

## You finished the C# course!

You can now write typed, compiled C# programs with classes, records, collections, LINQ and error handling, and you have seen how real .NET projects and web APIs are built. That is the foundation for back-end development, game development with Unity, and enterprise software.
