---
repo: ata-code-puzzles-set-two
activity: Greedy/Backpacking, Greedy/MeetingRoom, SlidingWindow/DistinctElements, SlidingWindow/MinimumSumSubset, TwoPointer/ContainerWithMostWater, TwoPointer/ThreeSum
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# 18 — Code puzzles II: greedy, sliding window, two pointers

**Source repo:** `ata-code-puzzles-set-two` · **Kind:** puzzle set (6) · **Prerequisites:** 17

## Why this module exists
[ADDED] Three more patterns that turn O(n²) or worse into O(n) or O(n log n). Each relies on one insight: sort and take the locally best choice (greedy), reuse the previous window's work (sliding window), or move whichever end can't improve the answer (two pointers).

## Read first (pre-lessons)
- [greedy](../../concepts/greedy.md) — sort by the right key, take locally best, and how to tell when greedy is wrong
- [two-pointers](../../concepts/two-pointers.md) — opposite-ends pointers on sorted or structured input

## Revisit
- [window-techniques](../../concepts/window-techniques.md) — the fixed-size sliding window (this set) vs the expanding window (module 10)
- [comparable-and-comparator](../../concepts/comparable-and-comparator.md) — `Comparator.comparing(...)`: sorting as preprocessing
- [problem-solving](../../concepts/problem-solving.md) — brute force → insight → proof sketch → code
- [big-o](../../concepts/big-o.md) — sort is O(n log n); state the cost of each solution

## The activity
[ACTIVITY] Each class: "Contains a problem that can be solved using the [Greedy / Sliding Window / Two-Pointer] Technique." One test each.
- **Greedy/Backpacking**: `getMaximumSnacks(List<Snack> snacks, int weightLimit)`, the most snacks that fit.
- **Greedy/MeetingRoom**: `getMaximumMeetings(List<Meeting> meetings)`, the most non-overlapping meetings.
- **SlidingWindow/DistinctElements**: `countDistinctElements(List<Integer> input, int k)` → distinct count for every window of size `k`.
- **SlidingWindow/MinimumSumSubset**: `findMinimumSum(List<Integer> input, int k)`, the minimum sum of `k` consecutive elements.
- **TwoPointer/ContainerWithMostWater**: `maxArea(int[] height)`, "find the maximum amount of water that can be contained by any two such vertical lines"; example `[1,8,6,2,5,4,8,3,7]` → 49.
- **TwoPointer/ThreeSum**: `threeSum(int[] nums)`, "return all the triplets… nums[i] + nums[j] + nums[k] == 0"; elements unique.

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew greedy-backpacking-test` per the repo README. Also `greedy-meetingroom-test`, `slidingwindow-distinctelements-test`, `slidingwindow-minimumsumsubset-test`, `twopointer-containerwithmostwater-test`, `twopointer-threesum-test`. No AWS. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Before coding a greedy solution, try to break it: find a small input where taking the locally best choice loses. If you can't, sketch why (the exchange argument: any optimal answer can be rewritten to start with the greedy choice). Every solution here is implemented in the checked-in code. Several cite Q&A sessions or LeetCode, so the useful exercise is to explain *why* each one works and state its Big-O.

## Flags in the source
- `DistinctElements`: "every subset of size k" means every contiguous sublist (window); comment typo `// CodCite:` (flag 37).
- Mutation of inputs: `Backpacking`/`MeetingRoom` call `.sort(...)` on the caller's list, and `ThreeSum` calls `Arrays.sort(nums)` on the caller's array. Fine for puzzles; a side effect to avoid in service code.
- `MinimumSumSubset` assumes `input.size() >= k` (otherwise `IndexOutOfBoundsException`). Stale `// TODO: Implement…` comments above finished code.

## After you finish
- [Greedy/Backpacking](02-debrief-backpacking.md)
- [Greedy/MeetingRoom](02-debrief-meeting-room.md)
- [SlidingWindow/DistinctElements](02-debrief-distinct-elements.md)
- [SlidingWindow/MinimumSumSubset](02-debrief-minimum-sum-subset.md)
- [TwoPointer/ContainerWithMostWater](02-debrief-container-with-most-water.md)
- [TwoPointer/ThreeSum](02-debrief-three-sum.md)
