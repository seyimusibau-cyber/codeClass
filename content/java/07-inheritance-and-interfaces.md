---
title: Inheritance and Interfaces
summary: Share behaviour between classes, and treat different objects in the same way.
quiz:
  - q: What does `class Car extends Vehicle` mean?
    options: ["A Vehicle is a kind of Car", "A Car is a kind of Vehicle and gets its fields and methods", "They are the same"]
    answer: 1
    why: extends means "is a kind of".
  - q: What is an interface?
    options: ["A list of methods that a class promises to have", "A screen with buttons", "A private class"]
    answer: 0
    why: Any class that implements it can be used in the same way.
  - q: Why write `@Override`?
    options: ["It makes the method faster", "It is needed for every method", "The compiler checks that you really are replacing a method"]
    answer: 2
    why: If you spell the name wrong, you get an error and not a hidden bug.
---

## extends: "is a kind of"

```java run
class Vehicle {
    protected final String name;

    Vehicle(String name) {
        this.name = name;
    }

    void move() {
        System.out.println(name + " moves");
    }
}

class Bus extends Vehicle {
    private final int seats;

    Bus(String name, int seats) {
        super(name);                // call the Vehicle constructor first
        this.seats = seats;
    }

    @Override
    void move() {
        System.out.println(name + " drives with " + seats + " seats");
    }
}

public class Main {
    public static void main(String[] args) {
        Vehicle bike = new Vehicle("Bike");
        Vehicle bus = new Bus("School bus", 40);
        bike.move();
        bus.move();
    }
}
```

`Bus` gets everything `Vehicle` has, and replaces `move` with its own version. `@Override` asks the compiler to check that you spelled it correctly.

Look at `bus`: the variable is a `Vehicle`, but Java still runs the **bus's** version. This is called **polymorphism**.

## Interfaces: a promise

An **interface** says what a class can do, not how:

```java run
import java.util.List;

interface Payment {
    String pay(int amount);
}

class Card implements Payment {
    public String pay(int amount) {
        return "Card charged N" + amount;
    }
}

class Transfer implements Payment {
    public String pay(int amount) {
        return "Waiting for a transfer of N" + amount;
    }
}

public class Main {
    static void checkout(Payment method, int amount) {
        System.out.println(method.pay(amount));
    }

    public static void main(String[] args) {
        for (Payment p : List.of(new Card(), new Transfer())) {
            checkout(p, 4500);
        }
    }
}
```

`checkout` does not care which kind of payment it gets. Next year you can add `Crypto` or `Cash`, and `checkout` stays exactly the same.

## Break a promise

```java error
interface Payment {
    String pay(int amount);
}

class Cash implements Payment {
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Cash());
    }
}
```

## Which should I use?

| Question | Use |
|---|---|
| Is it really a **kind of** the other thing? | `extends` |
| Does it only need to **do** the same job? | `interface` |
| Does it only **use** the other thing? | a field |

A car *has* an engine. It is not a kind of engine. So give `Car` a field of type `Engine`, and do not extend it.

**Tip:** A class can extend only one class, but it can implement many interfaces. When you are not sure, choose an interface.

## Fixed choices: enum

```java run
enum Status { WAITING, PAID, SENT }

public class Main {
    public static void main(String[] args) {
        Status order = Status.PAID;
        String message = switch (order) {
            case WAITING -> "Please pay";
            case PAID -> "We are packing your order";
            case SENT -> "On its way";
        };
        System.out.println(message);
    }
}
```

With an enum, nobody can set the status to `"piad"` by mistake.

## Practice

Make an interface `Shape` with a method `area()`. Write `Circle` and `Rectangle`, put several in a list, and print the total area.
