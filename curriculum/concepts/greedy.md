---
repo: ata-code-puzzles-set-two (Greedy/Backpacking, Greedy/MeetingRoom)
activity: 18 Backpacking, MeetingRoom
concepts: [C105]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Greedy algorithms (and when greedy is wrong)
**Source:** ATA 18 Greedy/* ("TODO: Implement an algorithm that utilizes the greedy technique") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Conceptual bridge

## The problem it solves
Optimization problems ("the maximum number of meetings", "the most snacks under a weight limit") can have exponentially
many combinations to try. A **greedy** algorithm makes the locally best choice at each step and never reconsiders. When
greedy is provably correct, you get an optimal answer in O(n log n) (usually a sort plus one pass) instead of trying every
subset.

## Definition
- **Greedy:** repeatedly take the option that looks best *right now* according to a rule, commit to it, and move on.
- **Typical shape:** **sort by the greedy key**, then one pass that accepts each item if it still fits.
- **It's only correct if** the problem has the *greedy-choice property* (some optimal solution starts with the greedy
  choice) and *optimal substructure* (what remains is a smaller instance of the same problem). Argue it with an
  **exchange argument**: "any optimal solution can swap its first choice for the greedy one without getting worse."
- **When greedy fails:** the classic counterexample is the 0/1 knapsack by **value** (maximize total value under a weight
  limit). Taking the best value-per-weight item first can miss the optimum. That needs **dynamic programming**.

## Mental model
Greedy is **packing a carry-on by always grabbing the smallest thing next** when all you care about is *how many* items
fit. It works because each small item leaves the most room for the rest. If you care about *value*, that same rule can
leave your laptop at home.

## Minimal example
```java
// Fewest coins for an amount using denominations {25, 10, 5, 1}: greedy (largest first) is optimal for THIS coin system.
static int fewestCoins(int amount) {
    int[] coins = {25, 10, 5, 1};
    int count = 0;
    for (int c : coins) {
        count += amount / c;
        amount %= c;
    }
    return count;
}
// Counterexample: coins {1, 3, 4}, amount 6. Greedy gives 4+1+1 (3 coins), but optimal is 3+3 (2 coins).
// Greedy isn't universally correct, so you must justify it for each problem.
```

## When to use it
- Interval scheduling (pick the most non-overlapping intervals: **sort by end time**).
- Maximizing a **count** under a capacity (sort ascending by cost).
- Canonical coin systems, Huffman coding, minimum spanning trees (Kruskal/Prim), Dijkstra's algorithm.

## When NOT to use it / alternatives
- When choices interact so that an early "best" blocks a better combination later (0/1 knapsack by value, arbitrary coin
  systems). Use dynamic programming or exhaustive search with pruning.
- If you can't articulate *why* the greedy choice is safe, test it against brute force on small inputs.

## Common mistakes
- **Wrong sort key.** For meetings, sorting by *start* time or by *duration* fails. Sort by **end** time.
- Off-by-one on boundaries: can a meeting start exactly when the previous one ends? (In the boot camp's example, `11-12`
  follows `9-11`, so yes.)
- Assuming greedy is optimal because it passed the examples. Find a counterexample or make an exchange argument.
- Sorting the caller's list in place (copy first).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 18 Greedy/Backpacking**: "return the maximum number of snacks that you could pack without exceeding the
  weight limit. Assume you only have one of each snack". With weights 8, 3, 9, 7, 4, 10 and limit 20: sort ascending and
  take 3, 4, 7 (14). Adding 8 would make 22, so the answer is **3 snacks**. Greedy is correct here because the goal is a
  *count*: swapping any chosen snack for a lighter unchosen one never hurts. If the goal were maximum *value*, greedy would
  be wrong.
- [ACTIVITY] **ATA 18 Greedy/MeetingRoom**: "return the maximum number of meetings that the meeting room can accommodate",
  meetings 13-14, 15-16, 8-12, 11-12, 9-11, 14-16 → **4** (`9-11, 11-12, 13-14, 15-16`). Sort by end time and take each
  meeting that starts at or after the last chosen end.
- *Bridge B03:* `Comparable`/`Comparator` → sorting → greedy. Both puzzles are "write the right comparator, then do one
  pass". See [comparable-and-comparator](comparable-and-comparator.md).
- Both methods carry "CodeCite: Zohra Q&A" (an attribution in the learner's solution).

## Check yourself
1. What two ingredients does a greedy algorithm usually have?
2. Why sort meetings by end time rather than start time?
3. Give a case where greedy gives a wrong answer.
4. Why is "smallest first" optimal for maximizing the *number* of snacks?
5. How can you gain confidence that a greedy rule is correct?

<details><summary>Answers</summary>

1. A sort by the greedy key, then a single pass that commits to each choice that still fits.
2. Finishing earliest leaves the most time for the remaining meetings. An early start can still run long and block several
   others.
3. Coins {1, 3, 4} for amount 6 (greedy 3 coins, optimal 2), or 0/1 knapsack by value.
4. Exchange argument: replacing any chosen snack with a lighter unchosen one keeps the count and frees capacity, so the
   lightest items form an optimal set.
5. Make an exchange argument, or compare it against brute force on many small random inputs.
</details>
