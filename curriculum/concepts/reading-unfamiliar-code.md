---
repo: ata-week-2 GroupWork/SubscribeAndSave (first); every project and Group Work
activity: 02 SubscribeAndSave; 07, 11, 15, 16, 20, 21 projects; all Group Work
concepts: [C07]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Reading an unfamiliar codebase
**Source:** ATA 02 GroupWork/SubscribeAndSave ("read a layered … app … make its tests pass") · **Tags:** [ADDED] · **Gap type:** Procedural, Conceptual bridge

## The problem it solves
On the job, most of your time goes to code you didn't write. Opening 20 files in alphabetical order and reading
top to bottom wastes hours and leaves you with no picture of how it fits together. You need a method for building a
mental map quickly enough to make one safe change.

## Definition
**Code reading** is building a working model of a system: its entry points, its main data types, how a request flows
through it, and where state is stored. The aim is to know enough to change one thing safely, not to understand
everything.

## Mental model
Read like a **tourist with a map, not a dictionary reader**. Find the entrances (entry points), follow one route all
the way through (one use case), and note the landmarks (core types). Fill in side streets only when a task takes you
there.

## Minimal example
A repeatable 30-minute routine:
1. **Build and run the tests.** Green/red tells you the starting state. `./gradlew test`.
2. **Skim the tree.** Package names usually reveal the layers (`service`, `dao`, `types`, `resources`).
3. **Find entry points.** `main` methods, controllers, Lambda handlers, `App` wiring classes.
4. **Trace one use case end to end.** E.g. "create a subscription": entry → service method → DAO → storage. Write the
   chain down.
5. **Read the core types.** The domain objects (e.g. `Subscription`) and their fields.
6. **Read tests as documentation.** Test names list the intended behaviors.
7. **Make a tiny change and see what breaks** (or set a breakpoint and step through; see Module 02's debugger lesson).

## When to use it
Whenever you join a project, start a Group Work, or open any of the ATA unit projects (07, 11, 15, 20) or team repos
(16, 21).

## When NOT to use it / alternatives
- For a single small class, just read it top to bottom.
- Don't try to understand everything before changing anything. Make a small change once you understand its path.
- If documentation or diagrams exist (`.puml`, a README with real content), read those first. They're rare in these
  repos.

## Common mistakes
- Reading generated or boilerplate code (`ATAUserHandler` is 418 lines of input plumbing) as if it mattered.
- Ignoring the tests.
- Changing code before confirming it builds.
- Trusting comments over code. [ACTIVITY] Several Javadocs here describe the wrong entity or a different app (flags 7,
  8).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 SubscribeAndSave** is the first unfamiliar codebase: `App` ("Provides inversion of control for the
  SNS MLP by instantiating all of the dependencies"), `SubscriptionDebugUtil` (a CLI to "exercise" the service),
  `SubscriptionService`, `SubscriptionDAO`, `SubscriptionFileStorage`, `StorageException`, `resources/` fakes for
  Amazon identity and product services, and `main()`-based test classes. Following "create subscription" from
  `SubscriptionDebugUtil` to `SubscriptionFileStorage` *is* the activity. *SNS = Subscribe-and-Save; MLP = minimum
  lovable product (Amazon shorthand, never defined in the repo).*
- [ACTIVITY] Every unit project starts with an existing multi-package codebase and `Task n` instructions.

## Check yourself
1. What are the first two things to do when you open an unfamiliar repo?
2. Why trace one use case end to end instead of reading every class?
3. In SubscribeAndSave, what does `App` tell you about how objects are created?
4. A Javadoc says "Represents a group" on a `ReadingLog` class. What do you trust?

<details><summary>Answers</summary>

1. Build it and run its tests. Then skim the package structure.
2. One complete path shows how the layers connect, which most changes depend on. Reading everything gives detail with no
   structure.
3. Dependencies are created in one place and passed in (inversion of control), so classes don't create their own
   collaborators ([dependency-injection](dependency-injection.md)).
4. The code (fields, methods, usage). That comment is a copy-paste error (flag 8).
</details>
