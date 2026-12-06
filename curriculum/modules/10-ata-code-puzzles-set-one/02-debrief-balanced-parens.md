---
repo: ata-code-puzzles-set-one
activity: GettingStarted/BalancedParens
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — GettingStarted/BalancedParens
**Source:** ata-code-puzzles-set-one / GettingStarted/BalancedParens · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
Three versions of "are the brackets balanced?", from instructor-led to solo.

## Why it was designed this way
[ADDED] The I do / we do / you do structure teaches the *framework* on a problem you've already seen (module 09). The
variants change the rules so that a memorised answer breaks and you have to reason again.

## What to notice
- Multiple bracket types: push openers; on a closer, the top of the stack must be its partner (a `Map<Character,
  Character>` of closer → opener keeps this tidy).
- The you-do rule, *reconstructed from the tests*: a `:` immediately before a bracket makes it an emoticon, so skip that
  bracket. Track the previous character.
- Edge cases worth an example each: empty string, only openers, a closer first, interleaved `([)]`.

## Where people get stuck
- Popping an empty stack: `EmptyStackException`. Check `isEmpty()` before you pop.
- Returning true without checking the stack is empty at the end.

## Flags in the source
- Methods checked in as `return false` (flag 43). Variant rules not in the repo (reconstructed).

## Connects forward
[problem-solving](../../concepts/problem-solving.md): every later puzzle follows this framework.
