---
repo: ata-week-12 (Recursion/Countdown, Recursion/LinkedList)
activity: 08 Countdown (RecursiveCountDown, RecursiveMagicIndex), LinkedList; 10 WordSearch (optional)
concepts: [C47]
gap_types: [Definitional, Debugging, Conceptual bridge]
status: draft
---

# Recursion
**Source:** ATA 08 Recursion/Countdown ("This recursive method will return a string consisting of all the integers from the target down to zero. ex: target=3 will return \"3210\"") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Debugging, Conceptual bridge

## The problem it solves
Some data is defined in terms of itself: a linked list is "a node followed by a (shorter) linked list", a folder contains
folders, a maze path is "one step plus a path from there". Writing loops over such structures means tracking your
position by hand. **Recursion** lets a method solve the small version of the problem by calling itself, and the shape of
the code matches the shape of the data.

## Definition
- A **recursive method** calls itself on a **smaller** input.
- Every recursive method needs:
  1. **Base case(s):** an input small enough to answer directly (empty list, `n == 0`, `node == null`). No recursive call.
  2. **Recursive case:** do a little work, then call yourself on an input that's **closer to the base case**.
- **Call stack:** each call gets its own frame (parameters and locals). Frames pile up until a base case returns, then
  unwind in reverse order. Too many frames throws a **`StackOverflowError`**.
- **Helper with extra parameters:** a public method with a simple signature often delegates to a private recursive helper
  that carries state (index, low/high bounds, current node).

## Mental model
**Trust the recursive call.** Assume `sum(rest)` already works. Your only job is: "given the answer for the rest, how do I
build the answer for the whole?" and "what's the smallest input I can answer outright?" It's like a line of people passing
a question back and the answers forward: nobody needs to know how long the line is.

## Minimal example
```java
// Count the digits of a non-negative number
static int digits(int n) {
    if (n < 10) {                     // base case
        return 1;
    }
    return 1 + digits(n / 10);        // smaller input, closer to base
}

// Recursion over a linked structure
static int length(Node node) {
    if (node == null) return 0;               // empty list
    return 1 + length(node.next);             // this node + the rest
}

// Helper carrying extra state: is the string a palindrome?
static boolean isPalindrome(String s) { return isPal(s, 0, s.length() - 1); }
private static boolean isPal(String s, int lo, int hi) {
    if (lo >= hi) return true;
    return s.charAt(lo) == s.charAt(hi) && isPal(s, lo + 1, hi - 1);
}
```
Trace `digits(345)`: `1 + digits(34)` → `1 + (1 + digits(3))` → `1 + (1 + 1)` = 3.

## When to use it
- Recursive data: linked lists, trees, nested folders, JSON.
- Divide and conquer: binary search, merge sort.
- Exploring choices: mazes, word search (depth-first search), permutations.

## When NOT to use it / alternatives
- Simple linear iteration over an array or list. A loop is clearer and can't overflow the stack.
- Very deep inputs (a 100,000-node list). Java has no tail-call optimization, so this overflows the stack. Use a loop or
  an explicit `Deque` as your stack.
- Naive recursion that recomputes the same subproblem (`fib(n-1) + fib(n-2)`) is exponential. Cache results
  (memoization) or iterate.

## Common mistakes
- **No base case, or one that's unreachable**, so you get a `StackOverflowError`. Check that every path shrinks the input.
- Forgetting to **`return`** the recursive call's result (`length(node.next);` instead of `return 1 + length(...)`).
- Base case for the wrong "empty": forgetting the empty-list case (every LinkedList test suite starts with
  `…_emptyList_…`).
- Mutating shared state (a field) instead of passing values through parameters and return values.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 08 Recursion/Countdown**: `RecursiveCountDown` ("PARTICIPANTS: replace this placeholder line with your
  implementation") and `RecursiveMagicIndex` ("accepts a sorted list of distinct values and returns a magic index if one
  exists… (-1) will be returned if one cannot be found"). The single-parameter signature `magicIndex(List<Integer>)`
  means you need a **private helper with `lo`/`hi`** to recurse efficiently. Since the list is sorted and distinct, it's a
  binary search. See the local lesson [binary search](../modules/08-ata-week-12/01-pre-binary-search.md) and
  [big-o](big-o.md).
- [ACTIVITY] **ATA 08 Recursion/LinkedList**: `sum`, `reverse`, `size`, `contains`, `max`, plus "TODO: update/override this
  method to be a recursive implementation" for `equals`/`hashCode`. The source notes that `get(n)` "is O(n)". *Bridge B05:*
  recursion on lists leads to recursion on grids/graphs in module 10.
- [ACTIVITY] **ATA 09 Serialization/Order**: "causes a stack overflow due to infinite recursion due to self-reference",
  which shows what happens when there's no base case.

## Check yourself
1. What two parts must every recursive method have?
2. What causes a `StackOverflowError`?
3. Write the base case for a recursive `sum(Node node)`.
4. Why does `magicIndex(List<Integer>)` need a helper method?
5. When would you rewrite a recursive method as a loop?

<details><summary>Answers</summary>

1. A base case that returns directly, and a recursive case that calls itself on a smaller input.
2. Too many frames on the call stack, usually because the base case is missing or never reached (or the input is very deep).
3. `if (node == null) return 0;`
4. Efficient recursion needs to track the current search range (`lo`, `hi`), which the public signature doesn't carry.
5. When the input can be very deep (risking stack overflow), or when a loop is simpler and clearer.
</details>
