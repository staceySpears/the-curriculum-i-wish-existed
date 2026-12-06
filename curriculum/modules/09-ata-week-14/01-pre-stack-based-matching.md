---
repo: ata-week-14 (GroupWork/KenzieJavaCompiler); ata-code-puzzles-set-one (GettingStarted/BalancedParens)
activity: GroupWork/KenzieJavaCompiler
concepts: [C97]
gap_types: [Procedural, Debugging]
status: draft
---

# Stack-based matching (balanced brackets)
**Source:** ATA 09 GroupWork/KenzieJavaCompiler `BalancedCurlyBraceValidator` ("ensures the curly braces in a file are evenly matched") · **Tags:** [ADDED] · **Gap type:** Procedural, Debugging

## The problem it solves
`{ ( } )` has one of each bracket, yet it's broken. Counting can't catch that, because the problem is **order**. Each
closing bracket must match the **most recently opened, still unclosed** bracket. "Most recent" means last in, first out:
a **stack** ([stacks-and-queues](../../concepts/stacks-and-queues.md)).

## Definition
For each character:
1. **Opening bracket** (`(`, `{`, `[`): push it.
2. **Closing bracket:** if the stack is empty, or the top isn't its partner, the string is **unbalanced**. Otherwise pop.
3. **Anything else:** ignore it.

At the end, it's balanced **only if the stack is empty** (nothing left unclosed). This is O(n) time and O(n) space in the
worst case.

**Single bracket type shortcut:** a counter works (`+1` for open, `−1` for close) *if* you also fail the moment it goes
negative, and require 0 at the end.

## Mental model
**Nesting dolls**: you can only close the doll you opened most recently. The stack is the pile of open dolls, and the top
one is the only one you're allowed to close.

## Minimal example
```java
static boolean balanced(String s) {
    Deque<Character> stack = new ArrayDeque<>();
    for (char c : s.toCharArray()) {
        switch (c) {
            case '(': case '{': case '[':
                stack.push(c);
                break;
            case ')': if (stack.isEmpty() || stack.pop() != '(') return false; break;
            case '}': if (stack.isEmpty() || stack.pop() != '{') return false; break;
            case ']': if (stack.isEmpty() || stack.pop() != '[') return false; break;
            default:  // letters, spaces, semicolons: ignore
        }
    }
    return stack.isEmpty();
}
// balanced("int f() { return a[0]; }") -> true;  balanced("{(})") -> false;  balanced("((") -> false
```

## When to use it
- Brackets, HTML/XML tags, nested comments, undo/redo pairs: any "open … close" structure that nests.

## When NOT to use it / alternatives
- Real parsing of a language, where brackets inside strings and comments must be skipped: you need a tokenizer or parser.
  The boot camp explicitly waives this ("Your implementation does not need to handle escaped curly braces within strings
  literals").

## Common mistakes
- **Pushing every character**, not just openers. Then the stack is never empty for real input.
- Popping without checking `isEmpty()` (an exception on input like `")"`).
- Forgetting the final `isEmpty()` check, so `"(("` passes.
- Using a raw `Stack` (`Stack st = new Stack<>();`), which loses type safety. Use `Deque<Character>`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 09 GroupWork/KenzieJavaCompiler**: `check(List<Character> fileCharacters)` and `checkExtension` (which
  "prints out debugging information"). The class doc says the file "must contain an even number of opening and closing
  curly braces" and that the check "does not perform any validation that the curly braces are in legal locations".
  **Flag (learner solution):** the checked-in `check()` pushes **every** non-closing character, letters included, onto a
  raw `Stack`. So a real Java file is always reported unbalanced. That's the first mistake above. Left unchanged; see the
  module 09 debrief.
- [ACTIVITY] Forward reference: **ATA 10 GettingStarted/BalancedParens** applies the same idea in three escalating variants
  ([problem-solving](../../concepts/problem-solving.md)).

## Check yourself
1. Why can't a single counter validate `"{(})"`?
2. What should happen to a letter like `x`?
3. After the loop, what condition means "balanced"?
4. What's wrong with pushing every character that isn't a matching close?

<details><summary>Answers</summary>

1. The counts balance, but the order is wrong. Only a stack checks that each close matches the most recent open.
2. Ignore it. Only bracket characters affect the stack.
3. The stack is empty.
4. Non-bracket characters pile up on the stack, so it's never empty at the end and every realistic input fails.
</details>
