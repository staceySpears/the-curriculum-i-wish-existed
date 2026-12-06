---
repo: design-assessment-package
activity: Logger, BookRequest, LibraryBook, Main
concepts: [C117, C113, C114, C56, C28]
gap_types: [Definitional, Tradeoff]
status: draft
---

# Debrief — Logger, BookRequest, LibraryBook, Main
**Source:** design-assessment-package / Logger, BookRequest, LibraryBook, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F24](00-module.md)

## What you built
A program that logs start and end through a Singleton, fetches five book records through a provided HTTP client, turns
pipe-delimited responses into `LibraryBook` objects, and prints them.

## Why it was designed this way
[ADDED] "Designing packages" means arranging responsibilities: `BookRequest` talks to the network, `Logger` records,
`LibraryBook` models, `Main` coordinates. Each class has one job.

## What to notice
- The Singleton is convenient but global. ATA replaces this pattern with injected dependencies
  ([dependency-injection](../../concepts/dependency-injection.md), Bridge B18).
- The pipe-delimited string is a homemade serialization format. JSON or a DTO would be safer.
- `toString` override makes `println(list)` readable.

## Where people get stuck
- Calling `new Logger()` instead of `Logger.getInstance()` (or the constructor is private and it won't compile).
- Splitting `"a|b|c"` with `split("|")`. `|` is a regex OR, so use `split("\\|")`.

## Flags in the source
- Lowercase class name. Network dependency.

## Connects forward
F26 makes you write the HTTP + Jackson half yourself. ATA 07 introduces real logging (Log4j).
