---
repo: intro-activity-while-loops (first); intro-activity-for-loops; intro-assessment-programming-logic; realworld-activity-exceptions (do-while)
activity: F06, F07, F08, F13, F14, F25
concepts: [C110, C119]
gap_types: [Tradeoff, Debugging, Assumed prerequisite]
status: draft
---

# Loops: `while`, `for`, for-each, `do-while`
**Source:** F06 Main, F07 Main, F25 Main · **Tags:** [ADDED] · **Gap type:** Tradeoff, Debugging, Assumed prerequisite

## The problem it solves
Repeating work by copy-pasting lines doesn't scale and can't adapt to data whose size you don't know. A loop repeats
a block until a condition says stop.

## Definition
| Form | Shape | Checks condition |
|---|---|---|
| `while (cond) { … }` | repeat while true | before each pass (may run 0 times) |
| `do { … } while (cond);` | repeat while true | **after** each pass (runs at least once) |
| `for (init; cond; update) { … }` | counter loop | before each pass |
| `for (T x : collection) { … }` | for-each | — visits every element |

`break` leaves the loop. `continue` skips to the next pass.

**Accumulator:** a variable declared before the loop and updated inside it (sum, count, max, product).

## Mental model
Every loop has the same four parts. A bug in any one of them is a loop bug:
1. **Start** (`int i = 0`)
2. **Keep-going test** (`i < n`)
3. **Body** (the work)
4. **Progress** (`i++`). Forget it and you get an **infinite loop**.

## Minimal example
```java
// while: unknown number of repeats
int balance = 1000, years = 0;
while (balance < 2000) { balance = balance * 107 / 100; years++; }

// for: counting
for (int i = 10; i >= 0; i -= 2) System.out.print(i + " ");   // 10 8 6 4 2 0

// for-each: every element, no index needed
int product = 1;                       // not 0! 0 × anything = 0
for (int n : new int[]{2, 3, 4}) product *= n;   // 24

// do-while: always ask at least once
java.util.Scanner in = new java.util.Scanner(System.in);
String answer;
do {
    System.out.print("Continue? (y/n) ");
    answer = in.nextLine();
} while (!answer.equalsIgnoreCase("n"));

// Random numbers in a range: 1..6 inclusive
int roll = new java.util.Random().nextInt(6) + 1;
```

## When to use it
- **for-each** when you only *read* each element. It's the clearest form, with no index to get wrong.
- **for** when you need the index (modify in place, compare neighbors, step by 2, go backwards).
- **while** when the number of repeats depends on something other than a count (input, a balance, a queue).
- **do-while** when the body must run once before the test makes sense (menus, prompts).

## When NOT to use it / alternatives
- Transforming or filtering collections in modern Java → streams ([streams](streams.md), ATA Module 17). FileValidator
  there makes you write the same logic both ways.
- Problems that are naturally self-similar → recursion ([recursion](recursion.md)).
- Don't modify a list while for-each-ing over it (`ConcurrentModificationException`). Use an iterator or `removeIf`.

## Common mistakes
- Off-by-one (`<=` vs `<`). Write out the first and last values the counter takes.
- An infinite loop from a missing or wrong update (`i--` when you meant `i++`).
- A product accumulator starting at 0, or a max accumulator starting at 0 when every value could be negative (start
  with the first element).
- Reusing one index variable across loops without resetting it.
- `Random.nextInt(27)` returns 0–26, not 1–27. Add 1.

## How it shows up in this boot camp
- [ACTIVITY] **F06** says "Use this as your index variable in all of your loops. But remember to reset it to zero …
  before each of your loop statements!" Kata 2: "Fix the following infinite loop … What is it missing?" *(Flag: the odd
  kata says "include the number 9" but means 19.)*
- [ACTIVITY] **F07**: "multiply every number … Hint 2: Remember that 0 times anything is 0. So your result variable
  should not start at zero". Also: "find the largest number … (But don't hardcode that, find it with a loop…)".
- [ACTIVITY] **F13 Exercise Two** asks for values 1–27 with `Random`. Your note in the repo, "can't get rid of the zero
  in the first index", is the off-by-one trap from the list above.
- [ACTIVITY] **F14** rolls dice 1000 times and re-rolls on 1s. **F20** runs a day-by-day simulation loop.
- [ACTIVITY] **F25** says "wrap the code inside the do-while loop with a try/catch block". It's the first `do-while`
  in the repos, and nothing introduces it beforehand. That is why this card covers it.

## Check yourself
1. How many times does `for (int i = 1; i < 10; i += 3)` run, and with which values?
2. Rewrite "print 20 down to 2, evens only" as a `while` loop.
3. Why must a menu loop be `do-while`, or a `while` with its first prompt before the loop?
4. Why can't you remove items from an `ArrayList` inside a for-each over it?

<details><summary>Answers</summary>

1. Three times: 1, 4, 7.
2. `int i = 20; while (i >= 2) { System.out.print(i + " "); i -= 2; }`
3. The decision depends on an answer you haven't asked for yet. `do-while` guarantees one prompt before the test.
4. The for-each uses an iterator that detects the list changed under it and throws `ConcurrentModificationException`.
   Use `iterator.remove()` or `list.removeIf(...)`.
</details>
