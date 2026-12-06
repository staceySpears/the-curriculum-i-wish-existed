---
repo: design-assessment-package
activity: Logger, BookRequest, LibraryBook, Main
concepts: [C117, C113, C114, C56, C28]
gap_types: [Definitional, Tradeoff]
status: draft
---

# F24 — Designing Packages (assessment): Library Books

**Source repo:** `design-assessment-package` · **Kind:** assessment · **Prerequisites:** F23

## Why this module exists
[ADDED] Gluing provided pieces together: a Singleton logger, an HTTP + JSON search client you call but don't write, and your own model class.

## Read first (pre-lessons)
- [creational-patterns](../../concepts/creational-patterns.md) — Singleton (and its testability cost)

## Revisit
- [http-and-json](../../concepts/http-and-json.md) — preview: read the provided sendGET and Jackson code
- [classes-and-objects](../../concepts/classes-and-objects.md) — LibraryBook.toString
- [lists](../../concepts/lists.md) — ArrayList<LibraryBook>

## The activity
[ACTIVITY] `Main.java`:
"1. Instantiate Singleton Logger object to log: 'Process starting'
2. Repeat for all five books listed (you do not need to loop): a. Call BookRequest.sendGET() b. Get the String response … c. Use Logger to log each response string
3. Write a public static method returnBookList() in Main.java — a. the method takes in 5 formatted Strings b. … instantiate the LibraryBook objects c. Add the LibraryBook objects to an ArrayList<LibraryBook> d. return the Arraylist<LibraryBook>
4. Call the returnBookList() and print the results … to make sure the method works and toString() is overridden.
5. User Logger to log: 'Process complete'
6. Unit Test your code with LibraryBookTest.java and MainTest.java"
`Logger.java`: "static Singleton instance of Logger - there can be only one". `BookRequest.java`: "base URL is set as constant", "replace all spaces in title and author with %20", "returns a pipe-delimited response string".

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist. **If the external API is down:** the repo has saved responses (`book_search_log.txt` holds logged responses from your run). Point a temporary method at the file (`Files.readString`) so you can practise the JSON-mapping half on its own.

## Module notes
[ADDED] Read `BookRequest` even though you don't modify it. It's a complete GET → JSON → DTO → string pipeline, and F26 asks you to write one. Its comments admit two shortcuts ("total hack"). Name what a real implementation would do instead: URL-encode properly, pick results deliberately.

## Flags in the source
- `documentDTO` class name starts lowercase (convention: `DocumentDTO`).
- Open Library availability not guaranteed (inventory flag 24).

## After you finish
- [Logger, BookRequest, LibraryBook, Main](02-debrief-library-books.md)
