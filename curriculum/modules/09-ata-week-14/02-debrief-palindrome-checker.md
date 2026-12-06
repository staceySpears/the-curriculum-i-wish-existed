---
repo: ata-week-14
activity: StacksAndQueues/PalindromeChecker
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — StacksAndQueues/PalindromeChecker
**Source:** ata-week-14 / StacksAndQueues/PalindromeChecker · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
`isPalindrome(Queue<Integer> q)`: true if the sequence reads the same both ways, without destroying the input queue.

## Why it was designed this way
[ADDED] A stack reverses and a queue preserves. Pushing the same items into both and popping in lockstep compares the
sequence with its reverse. The "does not destroy input" tests teach you not to consume a caller's data.

## What to notice
- The learner solution iterates `q` with for-each (which doesn't remove anything), copying into a `Stack` and a new
  `LinkedList`, and compares `pop()` with `remove()`. The input is untouched.
- `.equals` on `Integer`, not `==`: boxed values above 127 aren't cached, so `==` fails for large numbers.
- Only half the comparisons are needed. Comparing all n is still O(n) and simpler.

## Where people get stuck
- Calling `q.remove()` on the input directly. The `doesNotDestroyInputQueue` tests fail.

## Flags in the source
- Raw type `new LinkedList()` (flag 32): compiles with an unchecked warning; should be `new LinkedList<>()`.

## Connects forward
[stacks-and-queues](../../concepts/stacks-and-queues.md); stack-based matching in KenzieJavaCompiler below and
BalancedParens in module 10.
