---
title: C# and .NET Introduction
summary: What C# and .NET are, what people build with them, and how to run your first program.
quiz:
  - q: What is .NET?
    options: ["A website", "The platform that compiles and runs C# programs, with a huge library", "A text editor"]
    answer: 1
    why: .NET is the runtime, compiler tools and libraries that C# programs use.
  - q: Which line prints text in C#?
    options: ["print(\"Hi\");", "Console.WriteLine(\"Hi\");", "echo \"Hi\";"]
    answer: 1
    why: Console.WriteLine writes a line of text to the console.
  - q: What ends most statements in C#?
    options: ["A colon", "A semicolon", "A new line"]
    answer: 1
    why: Each C# statement ends with a semicolon.
---

**C#** (said "C sharp") is a modern programming language made by Microsoft. **.NET** is the free, open-source platform that runs it: the compiler, the runtime and a huge library of ready-made code.

C# is **typed** and **compiled**. Before your program runs, the compiler checks it carefully and refuses to run code with mistakes it can see. That makes C# a favourite for big, serious systems where bugs are expensive.

## What can you build with C# and .NET?

- **Web apps and APIs** with ASP.NET Core (banks, fintechs and big companies use it)
- **Games** with the Unity engine
- **Desktop apps** for Windows and Mac
- **Mobile apps** with .NET MAUI
- **Cloud services** on Microsoft Azure and elsewhere

## Your first C# program

```cs run
Console.WriteLine("Hello, world!");
```

`Console.WriteLine` prints a line of text. The semicolon `;` ends the statement.

```cs run
Console.WriteLine("My name is Ada");
Console.WriteLine(10 + 5);
Console.Write("No new line after this, ");
Console.WriteLine("so this continues it.");
```

## The compiler checks your code first

Forget a semicolon or misspell a name, and C# will not run at all. It tells you the line and the problem:

```cs error
Console.WriteLine("Hello")
Consol.WriteLine("World");
```

**Note:** Compiler errors feel strict at first, but they are a gift: every mistake the compiler catches is a bug your users never see.

## Comments

```cs run
// A single-line comment
/* A comment that can
   span several lines */
Console.WriteLine("Comments are ignored");
```

## Setting up .NET on your computer

1. Download the **.NET SDK** from **dot.net** (it is free, for Windows, Mac and Linux).
2. Install **VS Code** with the **C# Dev Kit** extension, or **Visual Studio**.
3. Check it works in a terminal:

```bash
dotnet --version
```

There are two ways to run code:

```bash
# Quick: run a single file (.NET 10 and later)
dotnet run hello.cs

# A full project, the way real apps are built
dotnet new console -o MyFirstApp
cd MyFirstApp
dotnet run
```

**Tip:** C# cannot run inside a web page the way JavaScript can, so this course has no in-browser editor. Every output you see here came from compiling and running the example with the real .NET compiler. Copy any example into a `.cs` file and run it with `dotnet run`.

## What's next?

In the next lesson you will store values in **variables** and meet C#'s types.
