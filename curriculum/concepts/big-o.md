---
repo: ata-week-12 (MagicIndex, LinkedList get "is O(n)"); ata-week-14 (scan); ata-week-17 (scan vs query); ata-code-puzzles-set-one/two
activity: 08 MagicIndex, LinkedList; 09 DynamoDBScan/*; 10 *; 13 scan vs query; 18 *
concepts: [C93]
gap_types: [Definitional, Assumed prerequisite, Tradeoff]
status: draft
---

# Big-O: how cost grows with input size
**Source:** none taught. First mention is the ATA 08 LinkedList comment "We normally would not want to call this method often on a linked list because it is O(n)" · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite, Tradeoff

> **Gap note:** C93 is used from module 08 through module 18 (puzzles, scan vs query) and never introduced.

## The problem it solves
Code that's instant on 10 items can take hours on 10 million. You need a way to say "this approach scales badly"
*before* running it, and to compare two solutions without benchmarking. **Big-O notation** describes how running time
(or memory) **grows** as the input size `n` grows, ignoring constants and machine speed.

## Definition
- **O(f(n))**: an upper bound on growth. Drop constants and lower-order terms: `3n² + 10n + 7` is **O(n²)**.
- Usually you state the **worst case**. Also state **space** (extra memory) separately.

| Big-O | Name | Example | n = 1,000,000 |
|---|---|---|---|
| O(1) | constant | `array[i]`, `HashMap.get` | 1 |
| O(log n) | logarithmic | binary search | ~20 |
| O(n) | linear | one loop over the input; `LinkedList.get(i)`; DynamoDB **scan** | 1,000,000 |
| O(n log n) | linearithmic | good sorting (`Collections.sort`) | ~20,000,000 |
| O(n²) | quadratic | nested loops over the same input | 10¹² (too slow) |
| O(2ⁿ) | exponential | naive recursive Fibonacci; all subsets | impossible |

**Rules of thumb:** sequential steps *add* (O(n) + O(n) = O(n)). Nested loops *multiply* (O(n)·O(n) = O(n²)). Halving the
problem each step gives O(log n).

## Mental model
Big-O is the **shape of the curve**, not the height. Ask: **"If I double the input, what happens to the work?"**
The same for O(1), plus one step for O(log n), double for O(n), four times for O(n²).

## Minimal example
```java
// O(n²) time, O(1) space: compare every pair
static boolean hasDuplicateSlow(int[] a) {
    for (int i = 0; i < a.length; i++)
        for (int j = i + 1; j < a.length; j++)
            if (a[i] == a[j]) return true;
    return false;
}

// O(n) time, O(n) space: trade memory for speed
static boolean hasDuplicateFast(int[] a) {
    Set<Integer> seen = new HashSet<>();
    for (int x : a) if (!seen.add(x)) return true;
    return false;
}

// O(n log n) time, O(1) extra space (if sorting in place is allowed)
static boolean hasDuplicateSorted(int[] a) {
    Arrays.sort(a);
    for (int i = 1; i < a.length; i++) if (a[i] == a[i - 1]) return true;
    return false;
}
```
Three correct answers with three different tradeoffs. Which one is "best" depends on n, on memory, and on whether you may
modify the input.

## When to use it
- Choosing between approaches in a puzzle or interview (state time and space for each).
- Spotting hidden loops: `list.contains` inside a loop is O(n²). So is `LinkedList.get(i)` inside a loop.
- Database access: a **scan** reads every item (O(n)), while a **key lookup/query** reads only matching items.

## When NOT to use it / alternatives
- For small, bounded `n` (a 10-item menu), readability beats asymptotics.
- Big-O hides constants. For real performance work, **measure** (profile or benchmark).

## Common mistakes
- Counting only *your* loops and missing library costs (`contains`, `indexOf`, `substring`, `remove(0)` on `ArrayList` are
  all O(n)).
- Saying "O(2n)". Constants are dropped, so it's O(n).
- Forgetting space complexity. The fast duplicate check uses O(n) memory.
- Treating average-case `HashMap` O(1) as guaranteed. It depends on a good `hashCode`. See
  [equals-and-hashcode](equals-and-hashcode.md).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 08 Recursion/LinkedList**: `get(n)` is documented as O(n). Using it in a loop to reverse the list is
  O(n²). **ATA 08 RecursiveMagicIndex**: a linear scan is O(n). Since the list is sorted, binary search is O(log n).
- [ACTIVITY] **ATA 09 DynamoDBScan/***: a scan reads the whole table, which costs time *and money* in proportion to table
  size. *Bridge B09:* scan vs query in module 13 is Big-O applied to a database. See
  [dynamodb-design-and-gsi](dynamodb-design-and-gsi.md).
- [ACTIVITY] **ATA 10 and 18 code puzzles**: each puzzle has a brute-force O(n²) solution and a better one (hash set,
  window, two pointers, sorting). See [problem-solving](problem-solving.md).

## Check yourself
1. Simplify: `5n + n² + 100`.
2. What's the time complexity of calling `list.contains(x)` (on an `ArrayList`) inside a loop over `list`?
3. Binary search on 1,000,000 sorted items takes about how many steps?
4. Why is a DynamoDB scan "O(n)" in both time and cost?
5. The `HashSet` duplicate check is faster. What does it cost you?

<details><summary>Answers</summary>

1. O(n²).
2. O(n²). `contains` is O(n), and it runs n times.
3. About 20 (log₂ 1,000,000 ≈ 20).
4. It reads every item in the table, and you're billed per item read.
5. O(n) extra memory.
</details>
