---
repo: hello-world
activity: Main
concepts: [C107, C14]
gap_types: [Definitional, Procedural]
status: draft
---

# Debrief — Main
**Source:** hello-world / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F01](00-module.md)

## What you built
A program that prints two lines: a greeting and your name.

## Why it was designed this way
[ADDED] The first assignment tests the *environment*, not you. A broken JDK, IDE, or Git setup surfaces here, when the
code is two lines long and can't be the problem.

## What to notice
- `public static void main(String[] args)` is the fixed entry point ([running-java](../../concepts/running-java.md)).
- `System.out.println` adds a newline. `System.out.print` doesn't.
- The file name `Main.java` matches `public class Main`.

## Where people get stuck
- The IDE has no JDK configured ("Project SDK is not defined").
- Editing the file but never committing and pushing, so nothing was turned in.

## Flags in the source
None that affect the task.

## Connects forward
Every intro repo (F02–F12) has the same "edit `Main.java`, run, compare output" loop. F13 adds Gradle and tests.
