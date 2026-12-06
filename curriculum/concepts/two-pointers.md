---
repo: ata-code-puzzles-set-two (TwoPointer/ContainerWithMostWater, TwoPointer/ThreeSum)
activity: 18 ContainerWithMostWater, ThreeSum
concepts: [C104]
gap_types: [Definitional, Procedural, Tradeoff]
status: draft
---

# The two-pointer technique
**Source:** ATA 18 TwoPointer/* ("Contains a problem that can be solved using the Two-Pointer Technique") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Tradeoff

## The problem it solves
"Find two lines that hold the most water" or "find all triples that sum to zero". Checking every pair is O(n²), and every
triple is O(n³). When the input is **sorted** (or has a structure that tells you which way to move), two indexes walking
toward each other can **rule out** whole groups of pairs at each step, which brings it down to O(n) per scan.

## Definition
- **Opposite ends:** `left = 0`, `right = n - 1`. Compare, then move **one** pointer inward based on a rule that provably
  discards only worse options. Stop when they meet.
- **Same direction (fast/slow):** both start at the beginning and move at different speeds (removing duplicates in
  place, cycle detection). Windows are a close cousin. See [window-techniques](window-techniques.md).
- **The key question:** *why* is it safe to move this pointer? There must be an argument that every pair you skip can't
  beat the best so far.
- **Often preceded by sorting** (O(n log n)), which dominates the cost. See
  [comparable-and-comparator](comparable-and-comparator.md).

## Mental model
Two people at opposite ends of a sorted bookshelf looking for two books whose prices add to $50. If the sum is too high,
the right person steps left (to cheaper books). If it's too low, the left person steps right. Each step eliminates a
whole row of impossible pairs.

## Minimal example
```java
// Sorted array: does any pair sum to target? O(n)
static boolean pairSum(int[] sorted, int target) {
    int left = 0, right = sorted.length - 1;
    while (left < right) {
        int sum = sorted[left] + sorted[right];
        if (sum == target) return true;
        if (sum < target) left++;      // need bigger: only moving left up can help
        else right--;                  // need smaller: only moving right down can help
    }
    return false;
}

// 3-sum = sort, then fix one element and run pairSum on the rest: O(n²) instead of O(n³)
```

## When to use it
- Sorted arrays or strings: pair/triple sums, closest pair, palindrome checks, merging two sorted lists.
- "Maximize area/width" problems where moving the limiting side is the only move that can help.

## When NOT to use it / alternatives
- Unsorted input where sorting would destroy needed index information. Use a hash map instead (pair-sum in O(n) without
  sorting, see [maps-and-sets](maps-and-sets.md)).
- When there's no rule for which pointer to move, it isn't a two-pointer problem.

## Common mistakes
- Moving both pointers at once, which skips valid answers.
- `while (left <= right)` when the problem needs two distinct elements (`<`).
- 3-sum duplicates: forgetting to skip equal neighbors after finding a triple (the boot camp's version says each element
  is unique, which simplifies this).
- Forgetting that the sort is the dominant cost when stating complexity.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 18 TwoPointer/ContainerWithMostWater**: "find the maximum amount of water that can be contained by any two
  such vertical lines", `height = [1,8,6,2,5,4,8,3,7]` → `49`, with "Area = length of shorter vertical line * distance
  between lines". Start at both ends and always move the **shorter** line inward. Moving the taller one can't increase the
  height limit and definitely reduces the width.
- [ACTIVITY] **ATA 18 TwoPointer/ThreeSum** (`ThreeSumUnique`): "Given an unsorted integer array nums, where each element is
  unique, return all the triplets … == 0", `[-1,0,1,3,2,-4]` → `[[-4,1,3],[-1,0,1]]`. Sort, fix `i`, then two-pointer
  over the rest.
- Both carry `CodeCite` attributions to LeetCode solutions (and "Zohra Q&A"), so the checked-in solutions are adapted
  from public references.

## Check yourself
1. What property of the input usually makes two pointers work?
2. In container-with-most-water, why move the shorter line?
3. What's the time complexity of sort-then-3-sum with two pointers?
4. When would you use a hash set instead of two pointers for pair-sum?

<details><summary>Answers</summary>

1. Sortedness, or some monotonic structure that tells you which pointer move can improve the answer.
2. The area is limited by the shorter line. Moving the taller one can only shrink the width without raising the limit.
3. O(n²): O(n log n) for the sort plus n passes of O(n).
4. When the input is unsorted and you need original indexes, or you want O(n) without sorting.
</details>
