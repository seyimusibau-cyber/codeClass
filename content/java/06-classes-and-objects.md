---
title: Classes and Objects
summary: Design your own types that hold data and know how to use it safely.
quiz:
  - q: What is the difference between a class and an object?
    options: ["None", "A class is the plan, and an object is one thing made from it", "An object is bigger"]
    answer: 1
    why: One house plan can be used to build many houses.
  - q: Why make fields `private`?
    options: ["So only the class's own methods can change them, safely", "To save memory", "So they cannot be used at all"]
    answer: 0
    why: Nobody outside can set the balance to a nonsense value.
  - q: When does a constructor run?
    options: ["When the program ends", "Every time you call a method", "When you make an object with `new`"]
    answer: 2
    why: It sets up the starting values.
---

A **class** is a plan. An **object** is a real thing made from that plan. One house plan can build a hundred houses.

```java run
class Dog {
    String name;
    int age;

    void bark() {
        System.out.println(name + " says woof!");
    }
}

public class Main {
    public static void main(String[] args) {
        Dog rex = new Dog();
        rex.name = "Rex";
        rex.age = 3;

        Dog bingo = new Dog();
        bingo.name = "Bingo";

        rex.bark();
        bingo.bark();
    }
}
```

- **Fields** (`name`, `age`) hold what an object knows
- **Methods** (`bark`) are what it can do
- `new` makes an object

## Constructors

A **constructor** sets up a new object. It has the same name as the class and no return type.

```java run
class Student {
    String name;
    int score;

    Student(String name, int score) {
        this.name = name;
        this.score = score;
    }
}

public class Main {
    public static void main(String[] args) {
        Student ada = new Student("Ada", 82);
        System.out.println(ada.name + " scored " + ada.score);
    }
}
```

`this.name` is the object's field. Plain `name` is the value that was passed in.

## Protect the data

What stops someone writing `account.balance = -1000000`? Make the field `private`, and only allow changes through methods that check:

```java run
class Account {
    private final String owner;
    private long balance;              // in kobo, so there are no decimals

    Account(String owner) {
        this.owner = owner;
    }

    void deposit(long amount) {
        if (amount <= 0) throw new IllegalArgumentException("Deposit must be more than zero");
        balance += amount;
    }

    boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }

    long getBalance() {
        return balance;
    }

    @Override
    public String toString() {
        return owner + ": N" + balance / 100;
    }
}

public class Main {
    public static void main(String[] args) {
        Account ada = new Account("Ada");
        ada.deposit(500_000);
        System.out.println(ada.withdraw(200_000));
        System.out.println(ada.withdraw(900_000));
        System.out.println(ada);
    }
}
```

This is called **encapsulation**. `toString` decides what is printed when you print the object.

## Records: classes that only hold data

If a class only carries values, a **record** writes the boring parts for you:

```java run
record Book(String title, String author, int pages) {}

public class Main {
    public static void main(String[] args) {
        Book a = new Book("Learn Java", "Ada Obi", 240);
        Book b = new Book("Learn Java", "Ada Obi", 240);

        System.out.println(a.title());
        System.out.println(a);
        System.out.println(a.equals(b));
    }
}
```

You get a constructor, a method to read each value, `equals` and `toString`. A record's values cannot be changed after you make it.

## What does static mean now?

A `static` method or field belongs to the **class**, not to one object. `Math.round(4.6)` is static, because you do not need to make a Math object first.

## Practice

Make a `Phone` class with a battery level from 0 to 100, and methods `use(int minutes)` and `charge()`. The battery must never go below 0 or above 100.
