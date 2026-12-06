---
repo: intro-assessment-decision-making (first); intro-assessment-iterating; datastruct-assessment-dynamic-lists; realworld-*
activity: F04, F10, F11, F18, F25, F28; ATA 02 SubscribeAndSave (ATAUserHandler)
concepts: [C60]
gap_types: [Definitional, Debugging]
status: draft
---

# Console input with `Scanner`
**Source:** F04 LifetimeSupply / FutureAge / TemperatureConversion · **Tags:** [ADDED] · **Gap type:** Definitional, Debugging

## The problem it solves
A program that only prints is a calculator with fixed numbers. To react to a person you need to read what they type.
Text arrives as characters, so you also have to turn `"42"` into the number 42.

## Definition
`java.util.Scanner` wraps an input source (here `System.in`, the keyboard) and gives you methods to read pieces of it:

| Method | Reads | Leaves behind |
|---|---|---|
| `nextLine()` | everything up to Enter, as a `String` | nothing (consumes the newline) |
| `nextInt()` / `nextDouble()` | the next number token | **the newline** |
| `next()` | the next word | the rest of the line |
| `hasNextInt()` | checks without consuming | — |

Convert text yourself with `Integer.parseInt(s)` / `Double.parseDouble(s)`. Both throw `NumberFormatException` on bad
text (see [exceptions](exceptions.md)).

## Mental model
Input is a **queue of characters** with a cursor. Every `next…` call moves the cursor. `nextInt()` stops *before* the
Enter key, so a `nextLine()` right after it reads the leftover empty string. That is the most common Scanner bug.

## Minimal example
```java
import java.util.Scanner;

public class Tip {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Bill amount: ");
        double bill = Double.parseDouble(in.nextLine());   // read whole line, then convert
        System.out.print("Your name: ");
        String name = in.nextLine();
        System.out.println(name + ", a 20% tip is " + (bill * 0.20));
    }
}
```
Reading everything with `nextLine()` and parsing yourself avoids the leftover-newline trap.

## When to use it
Small interactive console programs, drills, and debugging utilities.

## When NOT to use it / alternatives
- Reading **files**: use `Files.readAllLines` or a `BufferedReader` ([files-and-csv](files-and-csv.md)).
- **Services** don't read the keyboard. Input arrives as HTTP requests ([http-and-json](http-and-json.md)).
- **Testable programs**: code that calls `new Scanner(System.in)` deep inside logic is hard to test. Read input in
  one place and pass values to methods. [ACTIVITY] The ATA repos wrap this in `ATAUserHandler` for that reason.

## Common mistakes
- `nextInt()` followed by `nextLine()` → the second read returns `""`.
- Not validating: the user types `abc` and the program crashes with `InputMismatchException` /
  `NumberFormatException`.
- Creating several `Scanner`s on `System.in`. Create one and reuse it.
- Comparing the typed answer with `==` instead of `.equals` / `.equalsIgnoreCase`.

## How it shows up in this boot camp
- [ACTIVITY] **F04**: "Prompt the user for three things… Store each of these things in descriptively named variables."
  (LifetimeSupply). Also: "prompt for the year the user was born. Then prompt them for a year in the future."
  (FutureAge).
- [ACTIVITY] **F18** RSVP: "In a loop, collect each attendee name … when they enter a blank name, then stop looping".
  An empty `nextLine()` is the sentinel.
- [ACTIVITY] **F25** and **F28** wrap input parsing in `try/catch` inside a `do-while`, so bad input re-prompts
  instead of crashing.
- [ACTIVITY] **ATA 02 SubscribeAndSave** has a CLI using `ATAUserHandler`, the same idea behind a helper class.

## Check yourself
1. The user types `30⏎Ann⏎`. Your code calls `nextInt()` then `nextLine()`. What does `nextLine()` return?
2. Give two ways to fix that.
3. Why read with `nextLine()` and parse with `Integer.parseInt` instead of calling `nextInt()`?
4. How does a blank line work as a "stop" signal?

<details><summary>Answers</summary>

1. `""`, the rest of the line after `30`.
2. Call an extra `nextLine()` after `nextInt()` to consume the newline, or read every value with `nextLine()` and parse
   it.
3. Every read consumes a whole line (no leftovers), and bad text throws an exception you can catch and re-prompt on.
4. `nextLine()` returns `""` when the user just presses Enter. Loop `while (!line.isEmpty())`.
</details>
