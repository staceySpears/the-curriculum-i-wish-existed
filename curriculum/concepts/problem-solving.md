---
repo: ata-code-puzzles-set-one (GettingStarted/BalancedParens, GettingStarted/Coins); ata-code-puzzles-set-two
activity: 10 BalancedParens, Coins (and every puzzle in 10 and 18)
concepts: [C94]
gap_types: [Procedural, Contextual, Assumed prerequisite]
status: draft
---

# A problem-solving framework for coding puzzles
**Source:** ATA 10 GettingStarted/BalancedParens ("Drills to apply the problem-solving framework on variations of the Balanced Parentheses problem") · **Tags:** [ADDED] · **Gap type:** Procedural, Contextual, Assumed prerequisite

> **Gap note:** the activity names "the problem-solving framework", but its steps aren't checked into any repo. The
> we-do and you-do problems are "described in the classroom". The framework below is [ADDED], a standard one, not a
> reconstruction of Kenzie's exact steps. The *problems* are reconstructed from the tests (see below).

## The problem it solves
Faced with a new puzzle, the instinct is to start typing. That usually produces code that handles the first example and
breaks on the edge cases, and in an interview, a silence the interviewer can't follow. A framework gives you a
repeatable path from "I don't know" to working, tested code, and makes your thinking visible.

## Definition
A six-step loop:
1. **Understand.** Restate the problem in your own words. Pin down the inputs, outputs, and constraints (can it be empty?
   null? negative? how large?).
2. **Examples.** Work 3–5 examples by hand, including edge cases (empty, one element, all the same, no answer). These
   become your tests.
3. **Brute force.** State the simplest correct approach and its Big-O. Correct and slow beats fast and wrong.
4. **Optimize.** Look for repeated work. Can a hash set/map, sorting, a window, two pointers, a stack, or BFS remove it?
   State the new time/space complexity.
5. **Implement.** Write clean code with helper methods and clear names.
6. **Test and reflect.** Walk through your examples by hand, then run the tests. Afterwards ask: what pattern was this,
   and where else does it apply?

**Pattern cues:**

| Clue in the problem | Try |
|---|---|
| "pair/complement", "seen before?", "count occurrences" | hash set / hash map ([maps-and-sets](maps-and-sets.md)) |
| nested brackets, "most recent unmatched" | stack ([stacks-and-queues](stacks-and-queues.md)) |
| grid, maze, "shortest number of steps", "connected regions" | BFS ([grids-and-bfs](grids-and-bfs.md)) |
| "longest/shortest contiguous substring/subarray such that…" | sliding/expanding window ([window-techniques](window-techniques.md)) |
| sorted input, pair/triple sums, palindromes | two pointers ([two-pointers](two-pointers.md)) |
| "maximum number of non-overlapping…", scheduling | sort + greedy ([greedy](greedy.md)) |

## Mental model
It's **a pilot's checklist**, not a recipe. The steps don't solve the problem for you, but they make sure you never skip
the step that would have caught the bug (usually step 2, the examples).

## Minimal example
*Problem:* "Return the first character that appears only once in a string, or `'_'` if there isn't one."
1. **Understand:** input is a lowercase string, possibly empty. Output is a char.
2. **Examples:** `"leetcode"` → `l`; `"aabb"` → `_`; `""` → `_`; `"z"` → `z`.
3. **Brute force:** for each char, count it with an inner loop: O(n²).
4. **Optimize:** count all chars first (`int[26]` or a map), then scan again for the first count of 1: O(n) time, O(1) space.
5. **Implement:**
```java
static char firstUnique(String s) {
    int[] counts = new int[26];
    for (char c : s.toCharArray()) counts[c - 'a']++;
    for (char c : s.toCharArray()) if (counts[c - 'a'] == 1) return c;
    return '_';
}
```
6. **Test:** all four examples pass. Pattern: two-pass counting.

## When to use it
- Every unfamiliar puzzle, interview question, or take-home.
- Out loud in interviews. Steps 1–4 are where interviewers see how you think.

## When NOT to use it / alternatives
- Routine tasks you've done many times don't need the full ceremony. Still do step 2 (edge cases).

## Common mistakes
- Skipping examples and discovering the empty-input case in the test output.
- Optimizing before having a correct brute force.
- Not stating complexity, or stating it for the wrong part of the code.
- Treating "tests pass" as the end. Without step 6's reflection, the pattern doesn't stick.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 10 GettingStarted/BalancedParens**: three escalating variants tested by `BalancedParensTest`
  (I do / we do / you do):
  - **I do** (`instructorMethodHere`): only `(` and `)`. "If a closing paren appears without an opening paren, the string is
    not balanced. If an opening paren is not closed by the end of the string, it is not balanced."
  - **We do** (`ourMethodHere`): adds `{}` and `[]`, which must nest properly (`"({)}"` → false). *Reconstructed from the
    tests.*
  - **You do** (`yourMethodHere`): adds emoticons. From the test cases (`"(:))"` → true, `"(:)"` → false,
    `"(:-)"` → true), a colon *immediately* followed by a bracket appears to form an emoticon that doesn't count, while
    other characters are ignored. *Reconstructed from the tests; the classroom wording is lost.*
  - Run them with `./gradlew gettingstarted-balancedparens-i-do-test` (and `-we-do-`, `-you-do-`), per the repo README.
- [ACTIVITY] **ATA 10 GettingStarted/Coins**: the Pair-Sum problem in two forms. "Determine *whether* any two values in the
  provided list adds up to the provided balance", then "Find all the pairs". Brute force is O(n²); a hash set gives O(n).
  See the local lesson [hash lookup](../modules/10-ata-code-puzzles-set-one/01-pre-hash-lookup.md).
- [ACTIVITY] Every later puzzle (10 BFS/windows, 18 set two) is practice for the same loop.

## Check yourself
1. Why work examples *before* writing code?
2. What's the point of stating a brute-force solution you won't submit?
3. Which pattern does "longest substring with at most k distinct characters" suggest?
4. In the you-do variant, why is `"(:-)"` balanced but `"(:)"` not?

<details><summary>Answers</summary>

1. Examples expose edge cases and misunderstandings early, and they become your test cases.
2. It proves you understand the problem, gives a correct fallback, and sets a baseline complexity to improve on.
3. A sliding (expanding/contracting) window with a frequency map.
4. As reconstructed from the tests: `:)` is an emoticon, so `"(:)"` leaves `(` unmatched. In `"(:-)"` the colon isn't
   directly before a bracket, so `-` and `:` are ignored and `()` remains.
</details>
