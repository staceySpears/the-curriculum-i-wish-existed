---
repo: ata-code-puzzles-set-one (GettingStarted/Coins)
activity: GettingStarted/Coins
concepts: [C98]
gap_types: [Procedural, Tradeoff]
status: draft
---

# Hash lookup to beat O(n²): the pair-sum pattern
**Source:** ATA 10 GettingStarted/Coins (`KenzieCoins`: "Use this to explore solutions to the Pair-Sum interview problem.") · **Tags:** [ADDED] · **Gap type:** Procedural, Tradeoff

## The problem it solves
"Do any two values add up to the balance?" The obvious approach compares every pair, which is O(n²). The insight: for each
value `x`, you don't need to search for *a partner*. You know exactly which partner you need, `balance - x`. If you can
answer "have I seen that number?" in O(1), the whole problem becomes **one pass, O(n)**.

## Definition
- **Complement lookup:** for each `x`, compute `need = target - x`. If `need` is in a `HashSet` of values seen so far,
  you've found a pair. Otherwise add `x` and continue.
- **Why "seen so far":** checking before inserting prevents pairing an element with itself (`x + x == target` with only one
  `x`).
- **Counting variants:** if duplicates matter ("find all pairs", "how many pairs"), store **counts** in a
  `HashMap<Integer, Integer>` instead of a set.
- **Cost:** O(n) time, O(n) extra space. That's the classic time-for-memory trade ([big-o](../../concepts/big-o.md)).

## Mental model
A **guest list at the door**. As each guest arrives, you check whether their "partner" is already inside (O(1) list check)
instead of walking the whole room asking everyone.

## Minimal example
```java
// Whether any pair sums to target
static boolean anyPair(List<Integer> values, int target) {
    Set<Integer> seen = new HashSet<>();
    for (int x : values) {
        if (seen.contains(target - x)) return true;   // partner already seen
        seen.add(x);
    }
    return false;
}

// All pairs, respecting duplicates: [3, 3, 3] with target 6 gives three pairs (3,3)
static List<int[]> allPairs(List<Integer> values, int target) {
    Map<Integer, Integer> counts = new HashMap<>();
    List<int[]> pairs = new ArrayList<>();
    for (int x : values) {
        int partners = counts.getOrDefault(target - x, 0);
        for (int i = 0; i < partners; i++) pairs.add(new int[]{target - x, x});
        counts.merge(x, 1, Integer::sum);
    }
    return pairs;
}
```
Trace `anyPair([15, 4, 6], 21)`: see 15 (need 6, not seen) → see 4 (need 17) → see 6 (need 15, **seen**) → true.

## When to use it
- Pair-sum, two-sum, "is there a complement", detecting duplicates, counting frequencies, anagram grouping.
- Whenever a nested loop's inner loop is just *searching* for a specific value.

## When NOT to use it / alternatives
- Sorted input with tight memory: [two pointers](../../concepts/two-pointers.md) gives O(n) time and O(1) space.
- Tiny inputs: the nested loop is fine and simpler.

## Common mistakes
- Inserting before checking, which pairs an element with itself.
- Using a `Set` when duplicates matter ("May contain duplicates", per the Javadoc). Use counts.
- Defining "all pairs" inconsistently: are `(6, 15)` and `(15, 6)` the same pair? Do you report each index pair once?
  Read the tests and the `Pair` class's `equals` ([equals-and-hashcode](../../concepts/equals-and-hashcode.md)).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 10 GettingStarted/Coins**: the story is "I have a balance of 21 coins left over… maybe I could find an
  app for 15 coins, and another app for 6 coins". `anyPairSumsToBalance(int balance, List<Integer> values)` returns
  "*whether* any two values … add up". `findPairsThatSumToBalance` must "Find all the pairs". The values are "Never null,
  contains no null values. May contain duplicates." Note: "if you change the name of these methods you must also update
  the KenzieCoinsTest".
- Later: **ATA 18 ThreeSum** can be solved by fixing one number and running pair-sum (hash or two pointers) on the rest.

## Check yourself
1. What's the complement of `x` for target `t`?
2. Why check the set *before* adding `x`?
3. When do you need a `HashMap` of counts instead of a `HashSet`?
4. What does the O(n) solution cost that the O(n²) one doesn't?

<details><summary>Answers</summary>

1. `t - x`.
2. So `x` can't pair with itself when only one copy exists.
3. When duplicates affect the answer (counting or listing all pairs).
4. O(n) extra memory for the set or map.
</details>
