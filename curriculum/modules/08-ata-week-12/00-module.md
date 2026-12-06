---
repo: ata-week-12
activity: Recursion/Countdown (incl. MagicIndex), Recursion/LinkedList
concepts: [C47, C93, C95, C96, C25, C32]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# 08 — Recursion: Countdown, MagicIndex, LinkedList

**Source repo:** `ata-week-12` · **Kind:** activities (2, one with a sub-activity) · **Prerequisites:** 07

## Why this module exists
[ADDED] Recursion is the first technique in ATA where the code doesn't read top-to-bottom. You have to trust that a smaller call works. A linked list is the friendliest data structure to practise on, because every list is either empty or one node followed by a smaller list.

## Read first (pre-lessons)
- [recursion](../../concepts/recursion.md) — base case, recursive case, the call stack, and the "smaller problem" test
- [big-o](../../concepts/big-o.md) — why MagicIndex wants O(log n), and why a recursive `get(n)` on a linked list is O(n)

**Module-local lessons:**
- [Binary search](01-pre-binary-search.md) — MagicIndex is binary search with a twist and needs the halving idea before recursion

## Revisit
- [lists](../../concepts/lists.md) — the linked-list section: nodes, `head`, traversal
- [equals-and-hashcode](../../concepts/equals-and-hashcode.md) — `LinkedList` must override both, recursively
- [generics](../../concepts/generics.md) — `Node<T>` reappears in module 10

## The activity
[ACTIVITY]
- **Recursion/Countdown**: `RecursiveCountDown.countDown(int target)`, "This recursive method will return a string consisting of all the integers from the target down to zero. ex: target=3 will return \"3210\"". `RecursiveCountDownRunner` prints the result.
- **Countdown → MagicIndex** (sub-activity, own Gradle task): `RecursiveMagicIndex.magicIndex(List<Integer> list)` "accepts a sorted list of distinct values and returns a magic index if one exists. A magic index is a an index in a list that has the same value as the index." Tests cover no magic index (`-1`), empty list, first half, second half, first, last.
- **Recursion/LinkedList**: "A bare-bones singly-linked list implementation" of `Double`s. `addFirst`, `addLast`, `get`, `addAll`, `toString` are provided. You implement `sum`, `reverse`, `size`, `contains`, `max`, `hashCode`, `equals` (the last two marked "update/override this method to be a recursive implementation"). One Gradle task per method.

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew recursion-countdown-test` per the repo README. MagicIndex: `./gradlew recursion-magic-index-test`. LinkedList, one method at a time: `recursion-linkedlist-phase0`, `-sum`, `-reverse`, `-size`, `-contains`, `-max`, `-hashcode`, `-equals`. No AWS needed. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Every LinkedList method has the same shape: a public method that calls a private helper taking a `Node`. The helper's base case is `node == null`, and the recursive case does one node's worth of work plus a call on `node.getNext()`. Write `size` first, since it's the purest form, then `sum`, `contains`, and `max`. `reverse` and `equals` are the hard ones because they carry extra state (a list being built; a second node walking in step). Never assign to the list's own `head` inside a helper: that changes the list you're only supposed to be reading.

## Flags in the source
- README lists MagicIndex as its own activity, but its code lives in `Recursion/Countdown` (inventory flag 4).
- `RecursiveMagicIndex` Javadoc typo: "is a an index" (flag 31).
- Checked-in learner state: both Countdown methods are still placeholders. In `LinkedList`, the learner's `sumRecursive`/`reverseRecursive` assign `this.head = head`, so calling `sum()` walks the list's own head to `null` and empties it. `reverseRecursive` returns an empty list instead of a reversed one. `size`, `contains`, `max`, `hashCode` and `equals` still throw `UnsupportedOperationException` (flag 39).

## After you finish
- [Recursion/Countdown](02-debrief-countdown.md)
- [Recursion/Countdown → MagicIndex](02-debrief-magic-index.md)
- [Recursion/LinkedList](02-debrief-linked-list.md)
