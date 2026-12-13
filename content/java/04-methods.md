---
title: Methods
summary: Give a name to a piece of work, pass it values, and get an answer back.
quiz:
  - q: What does `void` mean in front of a method's name?
    options: ["It is private", "It gives nothing back", "It takes no values"]
    answer: 1
    why: A method that returns something has that type there, such as int.
  - q: Can two methods have the same name?
    options: ["Yes, if their parameters are different", "No, never", "Only in different files"]
    answer: 0
    why: This is called overloading. Java chooses by the values you pass.
  - q: A method changes its `int` parameter. What happens to the caller's variable?
    options: ["It changes too", "It becomes 0", "Nothing, the method has a copy"]
    answer: 2
    why: Java always passes a copy of the value.
---

Other languages say *function*. Java says **method**, because it always belongs to a class.

```java run
public class Main {
    static double addVat(double price) {
        return price * 1.075;
    }

    public static void main(String[] args) {
        System.out.printf("%.2f%n", addVat(1000));
        System.out.printf("%.2f%n", addVat(4200));
    }
}
```

- `double` is the type of the **answer**
- `(double price)` is the value it **needs**
- `return` sends the answer back
- `static` means you can use it without making an object first. Objects come in two lessons

Names start with a small letter and use capitals inside: `addVat`, `printReceipt`.

## Methods that only do something

```java run
public class Main {
    static void printReceipt(String item, int price) {
        System.out.println("-".repeat(16));
        System.out.println(item + ": N" + price);
        System.out.println("-".repeat(16));
    }

    public static void main(String[] args) {
        printReceipt("Pen pack", 1200);
    }
}
```

## The same name, different values

```java run
public class Main {
    static int area(int side) {
        return side * side;
    }

    static int area(int width, int height) {
        return width * height;
    }

    public static void main(String[] args) {
        System.out.println(area(5));
        System.out.println(area(5, 3));
    }
}
```

This is called **overloading**.

## Java passes copies

```java run
public class Main {
    static void tryToChange(int n) {
        n = 999;
    }

    public static void main(String[] args) {
        int n = 5;
        tryToChange(n);
        System.out.println(n);
    }
}
```

## Return early

Deal with the problems first, and the rest is simple:

```java run
public class Main {
    static String grade(int score) {
        if (score < 0 || score > 100) return "Not a real score";
        if (score >= 70) return "A";
        if (score >= 50) return "B";
        return "C";
    }

    public static void main(String[] args) {
        System.out.println(grade(82));
        System.out.println(grade(50));
        System.out.println(grade(120));
    }
}
```

**Tip:** If you cannot describe a method in one short sentence, it is probably doing too much. Split it in two.

## Practice

Write a method `isEven` that returns a `boolean`, and use it to print the even numbers from 1 to 20.
