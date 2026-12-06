---
repo: ata-week-12
activity: Recursion/Countdown (RecursiveMagicIndex)
concepts: [C96]
gap_types: [Definitional, Procedural, Debugging]
status: draft
---

# Binary search
**Source:** ATA 08 Recursion/Countdown `RecursiveMagicIndex` ("accepts a sorted list of distinct values and returns a magic index if one exists") · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Debugging

## The problem it solves
Finding something in an unsorted list means checking every element (O(n)). If the list is **sorted**, each comparison
tells you which **half** can't contain the answer, so you can throw it away. A million elements need about 20 comparisons
instead of a million.

## Definition
- **Precondition:** the data is sorted, or more generally, there's a test that's false then true (or true then false)
  across the range.
- **Algorithm:** keep a range `[lo, hi]`. Look at `mid`. If it's the target, done. If the target must be to the right,
  `lo = mid + 1`, otherwise `hi = mid - 1`. Stop when `lo > hi` (not found).
- **Midpoint:** `mid = lo + (hi - lo) / 2`, which avoids the overflow of `(lo + hi) / 2`
  ([integer overflow](../02-ata-week-2/01-pre-integer-overflow.md)).
- **Complexity:** O(log n) time. Iterative: O(1) space. Recursive: O(log n) stack frames.
- **Library:** `Collections.binarySearch(list, key)` and `Arrays.binarySearch(arr, key)`.

## Mental model
**Guess-the-number** with "higher" and "lower" hints: always guess the middle of what's left, and you halve the
possibilities every time.

## Minimal example
```java
// Recursive, with a helper carrying the range (the shape MagicIndex needs)
static int indexOf(List<Integer> sorted, int target) {
    return search(sorted, target, 0, sorted.size() - 1);
}
private static int search(List<Integer> a, int target, int lo, int hi) {
    if (lo > hi) return -1;                          // base case: empty range
    int mid = lo + (hi - lo) / 2;
    int v = a.get(mid);
    if (v == target) return mid;
    if (v < target) return search(a, target, mid + 1, hi);   // discard left half
    return search(a, target, lo, mid - 1);                   // discard right half
}
```
**Applying it to the magic index** (`a[i] == i`, sorted and distinct): compare `a.get(mid)` with `mid` instead of with a
target. If `a[mid] < mid`, then because values are distinct integers, every `a[j] < j` for `j < mid`, so search right.
If `a[mid] > mid`, search left.

## When to use it
- Sorted data with repeated lookups.
- "Find the first/last position where a condition flips" (searching on the answer).

## When NOT to use it / alternatives
- Unsorted data with one lookup: sorting first (O(n log n)) costs more than a linear scan.
- Many lookups by exact key: a `HashSet`/`HashMap` is O(1) ([maps-and-sets](../../concepts/maps-and-sets.md)).
- On a **linked list**: `get(mid)` is itself O(n), which destroys the benefit.

## Common mistakes
- `lo = mid` or `hi = mid` (instead of ±1), which loops forever when the range has two elements.
- `while (lo < hi)` vs `while (lo <= hi)` mismatched with how you update bounds. Pick one convention and trace a
  two-element case.
- Forgetting the sorted precondition, or that "distinct" matters (MagicIndex's reasoning breaks with duplicates).
- An empty list: `hi = -1`, so the base case must return immediately (tested: `magicIndex_emptyList_returnsNegative1`).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 08 Recursion/Countdown `RecursiveMagicIndex`**: "A magic index is a an index in a list that has the same
  value as the index" (the source typo "a an" is harmless). Return the index, or "(-1) … if one cannot be found". The
  public signature `magicIndex(List<Integer> list)` has no range parameters, so write a private recursive helper with
  `lo`/`hi`. Tests cover the first half, second half, first, last, empty, and none.
  A linear scan also passes the tests, which is why this lesson exists: the *sorted, distinct* wording is the hint that
  O(log n) is intended. See [recursion](../../concepts/recursion.md) and [big-o](../../concepts/big-o.md).

## Check yourself
1. What precondition does binary search require?
2. Why `lo + (hi - lo) / 2` instead of `(lo + hi) / 2`?
3. For MagicIndex, if `a[mid] > mid`, which half do you search, and why?
4. How many steps does binary search need for 1,000 items?

<details><summary>Answers</summary>

1. Sorted data (or a monotonic condition over the range).
2. `lo + hi` can overflow `int` for very large indexes.
3. The left half. Values are distinct and sorted, so for `j > mid`, `a[j] ≥ a[mid] + (j - mid) > j`, and no index on the
   right can match.
4. About 10 (log₂ 1000 ≈ 10).
</details>
