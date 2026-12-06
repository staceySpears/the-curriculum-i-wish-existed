---
repo: hello-world (first), all Foundations intro-* repos
activity: F01 Main
concepts: [C107]
gap_types: [Definitional, Procedural, Debugging]
status: draft
---

# Running a Java program
**Source:** F01 hello-world/Main · **Tags:** [ADDED] (task from [ACTIVITY]) · **Gap type:** Definitional, Procedural, Debugging

## The problem it solves
A computer cannot run the text you type. Java source has to be turned into something the machine can execute, and
the runtime has to know *where to start*. Until you can do this reliably, every other lesson is blocked. When it
breaks you also need to know which of the three steps failed: compile, start, or run.

## Definition
A **Java program** is one or more `.java` source files. The **compiler** (`javac`) turns them into `.class` bytecode.
The **JVM** (`java`) loads that bytecode and starts executing at a method with this exact signature:

```java
public static void main(String[] args)
```

**Synonyms:** "entry point" = `main`; "build" usually means compile (plus more, once Gradle is involved); "run
configuration" (IntelliJ) = the saved recipe telling the IDE which `main` to start.

## Mental model
Three stations on a line: **source** (`Greeter.java`) → `javac` → **bytecode** (`Greeter.class`) → `java` → **output**.
An error belongs to exactly one station:

| Station | Error looks like | Means |
|---|---|---|
| compile | `error: ';' expected`, `cannot find symbol` | the text isn't valid Java |
| start | `Could not find or load main class`, `main method not found` | the JVM can't find where to begin |
| run | `Exception in thread "main" …` | it started, then something went wrong |

The IDE's green ▶ button just runs both commands for you.

## Minimal example
```java
// Greeter.java  — file name must match the public class name
public class Greeter {
    public static void main(String[] args) {
        System.out.println("Ready.");
        System.out.println(2 + 3);      // prints 5
        System.out.println("2" + 3);    // prints 23 (string joining)
    }
}
```
```
$ javac Greeter.java     # creates Greeter.class
$ java Greeter           # no .class suffix
Ready.
5
23
```

## When to use it
Every program you write needs one `main` to start from. Use the bare `javac`/`java` commands at least once so you know
what the IDE and Gradle do on your behalf.

## When NOT to use it / alternatives
- Once a project has dependencies or tests, run it through **Gradle** (`./gradlew run`, `./gradlew test`) rather than raw
  `javac`. Gradle handles the classpath. See [gradle-and-libraries](gradle-and-libraries.md).
- Don't put real logic inside `main`. It should only call other methods. Code in `main` can't be tested on its own
  (see [methods](methods.md)).

## Common mistakes
- The file name doesn't match the public class (`Main.java` holding `public class Greeter`) → compile error.
- `main` is misspelled or has the wrong signature (`static void main()` with no `String[] args`) → start error.
- Editing a file and re-running a stale run configuration that points at another class.
- Reading only the last line of an error. The **first** line names the file and line number.

## How it shows up in this boot camp
- [ACTIVITY] **F01 hello-world** is exactly this: `Main.java` prints `"Hello World!"`, and the comment says
  "Edit the following line and put in your name".
- [ACTIVITY] Every intro repo README (F05, F09, F10, F12) says: "To test, run the `main()` method by going to the
  **Run** menu and selecting **Run (Main)** in IntelliJ IDEA." That is the IDE doing compile + start for you.
- From F13 on, repos have `build.gradle` and `gradlew`; there you run with Gradle instead (F13 module notes).

## Check yourself
1. You get `error: cannot find symbol` pointing at line 7. Which station failed, and is a `.class` file produced?
2. What is printed by `System.out.println(1 + 2 + "3")`? By `System.out.println("1" + 2 + 3)`?
3. Your program compiles, but `java Main` says "main method not found in class Main". Name two possible causes.
4. Why is it a bad idea to write all your logic inside `main`?

<details><summary>Answers</summary>

1. Compile. No: `javac` stops before writing bytecode for that file.
2. `33` (left to right: 1+2=3, then 3+"3"="33"). `123` (once a String is involved, `+` joins).
3. Wrong signature (missing `static`, `public`, or `String[] args`), or a misspelled name (`Main` vs `main`).
4. You can't call `main` from a test with different inputs and check a return value. Logic in its own methods can be
   tested and reused.
</details>
