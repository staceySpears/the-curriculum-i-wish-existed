---
repo: ata-code-puzzles-set-two
activity: TwoPointer/ContainerWithMostWater
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — TwoPointer/ContainerWithMostWater
**Source:** ata-code-puzzles-set-two / TwoPointer/ContainerWithMostWater · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
Pointers at both ends; compute the area; move the pointer at the **shorter** line inward; keep the max.

## Why it was designed this way
[ADDED] The area is limited by the shorter line. Moving the taller one inward can only shrink the width without raising
that limit, so it can never help. Moving the shorter one is the only move that might. That argument is why O(n) is
enough to cover the O(n²) pairs.

## What to notice
- With equal heights, either move is fine (the code moves `end`).
- There's no sort: the indices *are* the x-coordinates, so order matters.

## Where people get stuck
- Moving the taller pointer, or both.

## Flags in the source
- `// CodeCite: LeetCode … & Zohra Q&A`.

## Connects forward
[two-pointers](../../concepts/two-pointers.md).
