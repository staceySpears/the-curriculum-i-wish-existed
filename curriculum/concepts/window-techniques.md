---
repo: ata-code-puzzles-set-one (ExpandingWindow/KRepeatingElements, ExpandingWindow/MinimumWindow); ata-code-puzzles-set-two (SlidingWindow/DistinctElements, SlidingWindow/MinimumSumSubset)
activity: 10 KRepeatingElements, MinimumWindow; 18 DistinctElements, MinimumSumSubset
concepts: [C102, C103]
gap_types: [Definitional, Procedural, Tradeoff]
status: draft
---

# Sliding and expanding window techniques
**Source:** ATA 10 ExpandingWindow/* ("Contains a problem that can be solved using the Expanding Window Technique") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Tradeoff

## The problem it solves
"Find the shortest/longest **contiguous** substring or subarray such that…" The brute force checks every start and end:
O(n²) windows, each possibly O(n) to check. A **window** reuses work: as the right edge moves forward one step, you update
a running summary instead of recomputing it, so every element enters and leaves the window at most once, for O(n) total.

## Definition
- **Window:** the range `[left, right]` of the input under consideration, plus a running **summary** (sum, character
  counts, number of distinct elements…).
- **Fixed-size sliding window:** the width stays `k`. Add `a[right]`, remove `a[right - k]`.
- **Variable (expanding/contracting) window:**
  1. **Expand:** move `right` forward and add the new element to the summary.
  2. **Contract:** while the window is invalid (for "longest") or still valid (for "shortest"), remove `a[left]` and move
     `left` forward.
  3. Record the best answer at the right moment (after contracting for "longest", during contracting for "shortest").
- **Requirement:** validity must change **monotonically**. Growing the window can only break the condition, or can only
  satisfy it. If not, a plain window doesn't work. See the KRepeatingElements flag below.

## Mental model
A **caterpillar inching along**: the head (`right`) reaches forward and the tail (`left`) catches up. Neither ever moves
backward, which is why it's linear.

## Minimal example
```java
// Longest substring with no repeating characters. "abcabcbb" -> 3 ("abc")
static int longestUnique(String s) {
    Map<Character, Integer> counts = new HashMap<>();
    int left = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        char c = s.charAt(right);
        counts.merge(c, 1, Integer::sum);                  // expand
        while (counts.get(c) > 1) {                        // invalid: contract
            char out = s.charAt(left++);
            counts.merge(out, -1, Integer::sum);
        }
        best = Math.max(best, right - left + 1);           // valid: record
    }
    return best;
}
```

## When to use it
- Contiguous ranges ("substring", "subarray", "consecutive") plus an optimization ("longest", "shortest", "max sum") plus
  a condition you can maintain incrementally.

## When NOT to use it / alternatives
- Non-contiguous selections (subsequences, subsets): use DP, sorting, or greedy instead.
- Conditions that aren't monotonic. Negative numbers break "sum ≤ k" windows (use prefix sums). "Every character appears
  ≥ k times" also isn't monotonic.

## Common mistakes
- Off-by-one window length: it's `right - left + 1`.
- Recording the answer at the wrong point (before contracting when the window is still invalid).
- Forgetting to decrement or remove counts as `left` moves, so the summary drifts out of sync.
- Recomputing the summary from scratch each step (back to O(n²)).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 10 ExpandingWindow/MinimumWindow**: "return the minimum window substring of s such that every
  character in t (including duplicates) is included in the window", example `s = "ADOBECODEBANC"`, `t = "ABC"` →
  `"BANC"`. This is the canonical shortest-valid window: expand until all of `t` is covered, then contract while it stays
  covered.
- [ACTIVITY] **ATA 10 ExpandingWindow/KRepeatingElements**: "return the length of the longest substring of s such that the
  frequency of each character in this substring is greater than or equal to k".
  **Flag (doc):** the example says `result = aaa`, but the method returns an `int`, so the expected value is `3`.
  **Flag (technique):** the condition isn't monotonic. Adding a character can make the window invalid *or* valid, so a
  single expanding window doesn't work directly. Standard fixes: run the window once for each possible number of distinct
  characters `u = 1..26` (O(26·n)), or divide and conquer by splitting on characters that appear fewer than `k` times.
  The source labels it "Expanding Window Technique" without mentioning this.
- [ACTIVITY] **ATA 18 SlidingWindow/MinimumSumSubset**: "find the contiguous sublist of given length k that has the minimum
  sum value", `[1, 3, 4, 2, 8, 5, 3]`, `k = 3` → `8`. This is the canonical **fixed-size** window: keep a running sum and
  add the new element while subtracting the one that left.
- [ACTIVITY] **ATA 18 SlidingWindow/DistinctElements**: "find the number of distinct elements in every subset of size k",
  `[1, 3, 4, 2, 2, 5, 2]`, `k = 3` → `[3, 3, 2, 2, 2]`. A fixed window plus a frequency map; drop a key when its count hits 0
  and `map.size()` is the answer for each window ([maps-and-sets](maps-and-sets.md)). Note the Javadoc says "subset" but
  means contiguous **sublist**, and the attribution comment is misspelled `// CodCite:`.
- [ACTIVITY] Two-pointer techniques in module 18 are close relatives. See [two-pointers](two-pointers.md).

## Check yourself
1. Why is the window technique O(n) even though it has a nested `while` loop?
2. For "shortest valid window", when do you record the answer?
3. Why does a sum-based window break with negative numbers?
4. What does KRepeatingElements return for `s = "aaabb", k = 3`?

<details><summary>Answers</summary>

1. `left` and `right` each move forward at most n times in total, so the inner loop's total work across the whole run is O(n).
2. While contracting, each time the window is still valid, before shrinking it further.
3. Adding an element no longer only increases the sum, so "too big, shrink" is no longer a safe rule.
4. `3` (the substring `"aaa"`).
</details>
