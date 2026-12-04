---
title: Your First Web API with ASP.NET Core
summary: Create a real .NET project, understand its files, and build a small JSON API with ASP.NET Core minimal APIs.
quiz:
  - q: Which command creates a new empty web project?
    options: ["dotnet new web", "dotnet run web", "npm init"]
    answer: 0
    why: dotnet new web creates an ASP.NET Core project from the empty web template.
  - q: What does `app.MapGet("/questions", ...)` do?
    options: ["Downloads questions", "Answers GET requests to /questions", "Deletes questions"]
    answer: 1
    why: MapGet connects a URL path to the code that answers it.
  - q: Where do you add packages from NuGet?
    options: ["dotnet add package", "pip install", "apt-get"]
    answer: 0
    why: dotnet add package installs a NuGet package into the project.
---

So far every example has been a single file. Real .NET applications are **projects**. In this lesson you build a small web API: a program that answers requests from websites and mobile apps with JSON data. This is what ASP.NET Core is famous for.

**Note:** The code in this lesson runs a web server, so it is shown here rather than run on the page. Follow along on your own computer with the .NET SDK installed.

## Step 1: Create the project

```bash
dotnet new web -o QuizApi
cd QuizApi
dotnet run
```

Open the address it prints (something like `http://localhost:5000`) and you will see `Hello World!`.

## What is in a project?

| File | What it does |
|---|---|
| `QuizApi.csproj` | the project file: .NET version and packages |
| `Program.cs` | your code |
| `appsettings.json` | settings such as connection strings |
| `Properties/launchSettings.json` | the address and port used by `dotnet run` |

## Step 2: Return data as JSON

Replace `Program.cs` with:

```cs
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

var questions = new List<Question>
{
    new(1, "Physics", "What is the SI unit of force?", ["Joule", "Newton", "Watt", "Pascal"], 1),
    new(2, "Biology", "Which organelle is the powerhouse of the cell?", ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], 2),
};

app.MapGet("/questions", () => questions.Select(q => new { q.Id, q.Subject, q.Text, q.Options }));

app.MapGet("/questions/{id:int}", (int id) =>
    questions.FirstOrDefault(q => q.Id == id) is { } q
        ? Results.Ok(new { q.Id, q.Subject, q.Text, q.Options })
        : Results.NotFound());

app.MapPost("/questions/{id:int}/check", (int id, Attempt attempt) =>
{
    var q = questions.FirstOrDefault(q => q.Id == id);
    if (q is null) return Results.NotFound();
    return Results.Ok(new { correct = q.Answer == attempt.Choice, answer = q.Options[q.Answer] });
});

app.Run();

record Question(int Id, string Subject, string Text, string[] Options, int Answer);
record Attempt(int Choice);
```

Notice that the list of questions **leaves out the answer**, so students cannot cheat by reading the API.

## Step 3: Try it

Run `dotnet run`, then visit `/questions` in your browser. You will see JSON:

```text
[{"id":1,"subject":"Physics","text":"What is the SI unit of force?","options":["Joule","Newton","Watt","Pascal"]}, ...]
```

Check an answer from a terminal:

```bash
curl -X POST http://localhost:5000/questions/1/check -H "Content-Type: application/json" -d '{"choice":1}'
```

```text
{"correct":true,"answer":"Newton"}
```

## Packages from NuGet

**NuGet** is .NET's package library, like npm for JavaScript. For example, to add interactive API documentation:

```bash
dotnet add package Swashbuckle.AspNetCore
```

## Where next with .NET?

- **Entity Framework Core** to store questions in a real database
- **Authentication** so each student has their own account and scores
- **Blazor** to build the quiz's web front end in C# too
- Deploying to **Azure** or any Linux server

You now know how real .NET applications are structured. The final lesson pulls the course together in one program.
