---
repo: ata-week-14 (StacksAndQueues/PalindromeChecker, Playlist, SentenceBuilder; GroupWork/KenzieJavaCompiler)
activity: 09 PalindromeChecker, Playlist, SentenceBuilder, KenzieJavaCompiler; 10 BFS (queue)
concepts: [C31]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Stacks and queues
**Source:** ATA 09 StacksAndQueues/* and GroupWork/KenzieJavaCompiler ("ensures the curly braces in a file are evenly matched") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Conceptual bridge

## The problem it solves
Many problems only need access to **one end** of a collection: undo the most recent action, match the most recently
opened bracket, or serve requests in arrival order. A general `List` allows anything, so it doesn't express that intent
and invites mistakes like removing from the wrong end. Stacks and queues limit the operations to exactly what the problem
needs.

## Definition
- **Stack (LIFO, last in first out):** `push` adds to the top, `pop` removes from the top, `peek` looks at the top.
- **Queue (FIFO, first in first out):** `offer`/`add` adds at the back, `poll`/`remove` takes from the front, `peek`
  looks at the front.
- **In Java:**
  - Use **`Deque<T> stack = new ArrayDeque<>();`** with `push`/`pop`/`peek`. `java.util.Stack` is a legacy class
    (synchronized, extends `Vector`); its own Javadoc recommends `Deque`.
  - Use **`Queue<T> q = new ArrayDeque<>();`** (or `LinkedList`) with `offer`/`poll`/`peek`.
  - `poll`/`peek` return `null` when empty. `remove`/`element`/`pop` throw instead.
- All of these operations are O(1).

## Mental model
A **stack** is a pile of plates: you take the one you put down last. A **queue** is a line at a coffee shop: first come,
first served. The question to ask: **"Do I need the newest item or the oldest?"**

## Minimal example
```java
// Stack: undo history
Deque<String> undo = new ArrayDeque<>();
undo.push("type 'a'");
undo.push("type 'b'");
undo.pop();                      // "type 'b'" (most recent first)

// Queue: process jobs in arrival order
Queue<String> jobs = new ArrayDeque<>();
jobs.offer("job-1");
jobs.offer("job-2");
jobs.poll();                     // "job-1"

// Reverse a list's order with a stack
Deque<Integer> s = new ArrayDeque<>();
for (int x : List.of(1, 2, 3)) s.push(x);
while (!s.isEmpty()) System.out.print(s.pop());   // 321
```
See the local lesson [stack-based matching](../modules/09-ata-week-14/01-pre-stack-based-matching.md) for the bracket
problem.

## When to use it
- **Stack:** undo, backtracking, matching nested pairs (brackets, tags), reversing, depth-first search (explicitly or via
  recursion's call stack).
- **Queue:** processing in order (playlists, print jobs, request buffers), **breadth-first search**.

## When NOT to use it / alternatives
- When you need random access by index, use a `List`.
- When you need the *highest priority* rather than the oldest, use a `PriorityQueue`.
- Matching a single kind of bracket only needs a counter that must never go negative. A plain total count fails on `}{`.

## Common mistakes
- `pop()` on an empty stack throws an exception. Check `isEmpty()` first, or use `poll`/`peek`.
- Using `Stack` or `Vector` in new code instead of `ArrayDeque`.
- Mixing up ends: calling `addLast` and `pollLast` on a `Deque` gives you a stack, not a queue.
- Raw types: `Queue<Integer> queue = new LinkedList();` compiles with an "unchecked" warning. Write `new LinkedList<>()`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 09 StacksAndQueues/SentenceBuilder**: a `Stack<String>` (legacy class, see above) with `push`/`pop`.
  **Playlist**: a `Queue<Song>` ("TODO: implement this"). **PalindromeChecker**: compares `numberStack.pop()` with
  `queue.remove()`. A stack reverses the order and a queue preserves it, so if they match, it's a palindrome.
  **Flag:** `PalindromeChecker` declares `Queue<Integer> queue = new LinkedList();`, a raw type. It works (only a compiler
  warning) and is left unchanged.
- [ACTIVITY] **ATA 09 GroupWork/KenzieJavaCompiler**: `BalancedCurlyBraceValidator`: "ensures the curly braces in a file
  are evenly matched. The file must contain an even number of opening and closing curly braces. This check does not
  perform any validation that the curly braces are in legal locations in the file." `checkExtension` adds debug output
  ("separating these out so we can see both the basic solution and the extension solution").
  **Flag (learner solution, not starter code):** the checked-in `check()` (marked "//CodeCite: webrewrite.com") pushes
  *every* character that isn't a matching close onto a raw `Stack`, letters and spaces included. So any real Java file
  ends with a non-empty stack and is reported unbalanced. The fix is to push only opening brackets and ignore other
  characters. Left unchanged; see the module 09 debrief.
- [ACTIVITY] *Bridge B04:* the queue becomes the engine of BFS in module 10. See [grids-and-bfs](grids-and-bfs.md).

## Check yourself
1. LIFO or FIFO: which is a stack?
2. Which Java type should you use for a stack, and why not `Stack`?
3. Why does "push everything onto a stack, then pop" reverse the order?
4. Why does a simple open/close counter fail to validate `}{`?
5. Which structure drives breadth-first search?

<details><summary>Answers</summary>

1. A stack is LIFO.
2. `Deque` with `ArrayDeque`. `Stack` is a synchronized legacy class built on `Vector`, and its own docs recommend `Deque`.
3. The last item pushed is the first popped, so items come out in reverse insertion order.
4. The counts balance (1 and 1), but a close appears before any open. Only a stack (or checking that the count never goes
   negative) catches ordering errors.
5. A queue.
</details>
