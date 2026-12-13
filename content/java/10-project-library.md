---
title: "Project: A Small Library"
summary: Build a library system with classes, lists, exceptions and streams working together.
quiz:
  - q: Why does `Library` keep its map private?
    options: ["Maps must be private", "So books can only change through methods that check the rules", "To use less memory"]
    answer: 1
    why: Nobody can lend the same book twice by going around the checks.
  - q: Why use an `enum` or exception, and not just print an error inside `Library`?
    options: ["The caller can decide what to do about the problem", "Printing is not allowed", "It is shorter"]
    answer: 0
    why: A phone app and a website would show the problem in different ways.
  - q: What should you add first before real people use it?
    options: ["More colours", "A longer name", "A way to save the data, such as a database"]
    answer: 2
    why: At the moment everything is lost when the program stops.
---

A library must know which books it has, who borrowed them, and never lend the same book twice.

```java run
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

class LibraryException extends RuntimeException {
    LibraryException(String message) {
        super(message);
    }
}

class Book {
    private final String code;
    private final String title;
    private String borrower;               // null means it is on the shelf

    Book(String code, String title) {
        this.code = code;
        this.title = title;
    }

    String code() { return code; }
    String title() { return title; }
    boolean isOut() { return borrower != null; }

    void lendTo(String person) {
        if (isOut()) throw new LibraryException(title + " is already with " + borrower);
        borrower = person;
    }

    void giveBack() {
        if (!isOut()) throw new LibraryException(title + " was not borrowed");
        borrower = null;
    }

    @Override
    public String toString() {
        return code + " " + title + (isOut() ? " (with " + borrower + ")" : "");
    }
}

class Library {
    private final Map<String, Book> books = new TreeMap<>();

    void add(Book book) {
        if (books.putIfAbsent(book.code(), book) != null) {
            throw new LibraryException("Code " + book.code() + " is already used");
        }
    }

    Book find(String code) {
        Book book = books.get(code);
        if (book == null) throw new LibraryException("No book with code " + code);
        return book;
    }

    List<Book> onTheShelf() {
        return books.values().stream()
            .filter(b -> !b.isOut())
            .sorted(Comparator.comparing(Book::title))
            .toList();
    }

    List<Book> search(String words) {
        String wanted = words.toLowerCase();
        return books.values().stream()
            .filter(b -> b.title().toLowerCase().contains(wanted))
            .toList();
    }
}

public class Main {
    static void attempt(Runnable action) {
        try {
            action.run();
        } catch (LibraryException e) {
            System.out.println("Sorry: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        Library library = new Library();
        library.add(new Book("J1", "Learn Java"));
        library.add(new Book("P1", "Learn Python"));
        library.add(new Book("M1", "Maths for Everyone"));

        attempt(() -> library.find("J1").lendTo("Ada"));
        attempt(() -> library.find("J1").lendTo("Bayo"));
        attempt(() -> library.find("X9").lendTo("Bayo"));

        System.out.println("Search: " + library.search("learn"));
        System.out.println("On the shelf: " + library.onTheShelf());

        attempt(() -> library.find("J1").giveBack());
        System.out.println("On the shelf: " + library.onTheShelf().size() + " books");
    }
}
```

## Read it in pieces

1. **`Book`** knows its own rules. You cannot lend it twice, because `lendTo` checks.
2. **`Library`** looks after many books and finds them quickly by code.
3. **`LibraryException`** carries a clear message about what went wrong.
4. **`attempt`** shows the message and carries on, so one mistake does not stop the program.

In a real project, each class goes in its own file.

## Make it your own

1. Add the date a book is due back with `LocalDate`, and list the late ones.
2. Limit each person to three books.
3. Save the books to a file and load them when the program starts.
4. Add a menu with `Scanner`.

## Where to go next

- **JUnit**, to test your classes
- **Maven** or **Gradle**, to manage bigger projects
- **Spring Boot**, to build web servers and APIs
- **Kotlin**, for modern Android apps. It works together with Java
- [SQL](../sql/index.html), to keep the data in a database

Well done for finishing the course!
