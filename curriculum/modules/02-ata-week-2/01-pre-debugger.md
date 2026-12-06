---
repo: ata-week-2
activity: Debugging/WordAnalyzer
concepts: [C06]
gap_types: [Procedural, Debugging, Assumed prerequisite]
status: draft
---

# Using a debugger
**Source:** ATA 02 Debugging/WordAnalyzer ("A class that finds character patterns in words. Adapted from http://www.horstmann.com/bigj/help/debugger/tutorial.html") · **Tags:** [ADDED] · **Gap type:** Procedural, Debugging, Assumed prerequisite

> **Gap note:** the activity is *about* the debugger, but the repo contains no instructions for using one. The
> walkthrough was on the LMS. This lesson replaces it. Steps are for IntelliJ IDEA, the IDE the boot camp used.

## The problem it solves
A test prints `FAIL: expected 4, got 3`. You could stare at the code, or scatter `System.out.println` everywhere and
re-run. A **debugger** pauses the running program at a line you choose and lets you inspect every variable, then step
forward one line at a time. You *watch* the bug happen instead of guessing.

## Definition
- **Breakpoint:** click the gutter next to a line (red dot). Execution pauses *before* that line runs.
- **Debug run:** right-click a test or `main`, then **Debug** (bug icon), not Run.
- **Stepping:**
  - **Step Over** (F8) runs the current line, without entering method calls.
  - **Step Into** (F7) enters the method called on this line.
  - **Step Out** (Shift+F8) finishes the current method and returns to the caller.
  - **Resume** (F9) runs to the next breakpoint.
- **Variables pane:** current values of locals and fields. **Watches/Evaluate Expression** (Alt+F8) compute any expression,
  e.g. `word.charAt(i + 1)`, in the paused context.
- **Conditional breakpoint:** right-click the dot and add a condition such as `i == 12`, so it only pauses when it matters.
- **Call stack (Frames):** which methods called which to reach this line.

## Mental model
The debugger is a **pause button and a magnifying glass** for your program. A bug is the moment where **what you expect
a variable to be** and **what it actually is** diverge. Set a breakpoint just before you suspect that moment, then step
until expectation and reality disagree.

## Minimal example
```java
static int countVowels(String s) {
    int count = 0;
    for (int i = 1; i < s.length(); i++) {   // bug: should start at 0
        if ("aeiou".indexOf(s.charAt(i)) >= 0) count++;
    }
    return count;
}
// countVowels("apple") returns 1, but you expected 2.
```
1. Breakpoint on the `if` line. Debug the test.
2. The first pause shows `i = 1`, `s.charAt(i) = 'p'`. Wait, where did `'a'` (index 0) go?
3. Expectation (start at index 0) ≠ reality (`i` starts at 1), so the bug is in the loop header.

## When to use it
- Any time the output is wrong and the reason isn't obvious within a minute of reading.
- Understanding unfamiliar code: step through it to see what actually runs ([reading-unfamiliar-code](../../concepts/reading-unfamiliar-code.md)).

## When NOT to use it / alternatives
- Production issues you can't pause: use [logging](../../concepts/logging.md).
- Timing and concurrency bugs, where pausing changes the behavior.
- A quick one-off value check: a temporary print is fine. Remove it before committing.

## Common mistakes
- Clicking **Run** instead of **Debug**, so breakpoints are ignored.
- Stepping *over* the method that contains the bug. Use Step Into on suspicious calls.
- Setting the breakpoint *after* the bad value was produced. Move it earlier.
- Fixing the symptom you see (adjusting the expected value) instead of the cause.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 Debugging/WordAnalyzer**: three methods (`firstRepeatedCharacter`, `firstMultipleCharacter`,
  `countRepeatedCharacters`) with planted bugs, checked by `WordAnalyzerTest.runAllTests()` (run it with
  `./gradlew debugging-wordanalyzer-test`, per the repo README, or debug the test in IntelliJ).
- **Practice target:** in the checked-in code, `countRepeatedCharacters` starts its loop at `i = 1`. Debug
  `expectRepeatCountToBe("aabbcdaaaadcbb", 4)` with a breakpoint on the loop and watch the leading `"aa"` group get
  skipped (hand-traced, it returns 3). See the module 02 debrief for the full flag.

## Check yourself
1. What's the difference between Step Over and Step Into?
2. Your breakpoint never triggers. Name two likely causes.
3. How do you pause only on the 500th loop iteration?
4. When is logging better than a debugger?

<details><summary>Answers</summary>

1. Step Over runs the whole line, including any method calls. Step Into enters the called method.
2. You started with Run instead of Debug, or that line never executes (wrong branch, or an exception earlier).
3. A conditional breakpoint, e.g. `i == 499`.
4. When you can't pause the program (production, concurrency) or need a record over time.
</details>
