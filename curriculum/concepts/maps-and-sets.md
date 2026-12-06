---
repo: ata-week-7 (Mocks/Portfolio, RackMonitor); ata-code-puzzles-set-one (Coins, windows); ata-week-25 (Drills); ata-code-puzzles-set-two (DistinctElements, ThreeSum)
activity: 05 Portfolio, RackMonitor; 10 Coins, KRepeatingElements, MinimumWindow; 17 Drills, ListProcessing; 18 DistinctElements, ThreeSum
concepts: [C29, C30]
gap_types: [Definitional, Assumed prerequisite, Tradeoff]
status: draft
---

# `Map` and `Set`
**Source:** none taught directly. First *used* in ATA 05 Mocks/Portfolio (`removeStocks_exactlyEnoughStockInPortfolio_removesFromMap`) · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite, Tradeoff

> **Gap note:** the inventory found no activity that *introduces* `Map` or `Set` (C29, C30 are "—" in the *introduced*
> column). They're used from module 05 on. This card fills that gap.

## The problem it solves
A `List` answers "what's at position 3?" Most real questions aren't about position: "what's the price of SKU `B07X`?"
or "have I already seen this order id?" With a list, both mean scanning every element (O(n)). A **`Map`** looks up a
value by key, and a **`Set`** answers "is it in here?", both in about O(1) on average.

## Definition
- **`Map<K, V>`** stores key → value pairs with unique keys. Core API: `put(k, v)` (replaces any existing value),
  `get(k)` (returns `null` if absent), `getOrDefault(k, d)`, `containsKey(k)`, `remove(k)`, `keySet()`, `values()`,
  `entrySet()`, and `merge(k, v, fn)`/`computeIfAbsent(k, fn)` for "update or create".
- **`Set<E>`** is a collection with no duplicates: `add(e)` returns `false` if `e` was already present, plus
  `contains(e)` and `remove(e)`.
- **Implementations:**

| | Order | Lookup | Needs |
|---|---|---|---|
| `HashMap` / `HashSet` | none (don't rely on it) | O(1) average | correct `equals` + `hashCode` |
| `LinkedHashMap` / `LinkedHashSet` | insertion order | O(1) average | same |
| `TreeMap` / `TreeSet` | sorted | O(log n) | `Comparable` or a `Comparator` |

## Mental model
A `Map` is a **coat check**: hand over a ticket (key) and get your coat (value). There's one coat per ticket, and a new
coat on the same ticket replaces the old one. A `Set` is a **guest list**: either your name is on it or it isn't, and
writing it twice doesn't add you twice.

## Minimal example
```java
// Count word frequency
Map<String, Integer> counts = new HashMap<>();
for (String word : text.split("\\s+")) {
    counts.merge(word, 1, Integer::sum);       // insert 1, or add 1 to the existing count
}
int theCount = counts.getOrDefault("the", 0);

// Iterate entries (not keySet + get, which does a second lookup)
for (Map.Entry<String, Integer> e : counts.entrySet()) {
    System.out.println(e.getKey() + " -> " + e.getValue());
}

// Group into lists
Map<String, List<Order>> byCustomer = new HashMap<>();
for (Order o : orders) {
    byCustomer.computeIfAbsent(o.getCustomerId(), id -> new ArrayList<>()).add(o);
}

// De-duplicate / "seen before?"
Set<String> seen = new HashSet<>();
for (String id : incomingIds) {
    if (!seen.add(id)) {
        System.out.println("duplicate: " + id);
    }
}
```

## When to use it
- **Map:** lookup by id, counting, grouping, caching, and any "for each X, remember Y".
- **Set:** de-duplication, "have I visited this?" (BFS), membership tests, and pair-sum problems ("is `target - x` in
  the set?").

## When NOT to use it / alternatives
- When order or position matters, use a `List`. To keep it sorted, use a `TreeMap`.
- For small dense integer keys (0..25 for letters), an `int[26]` is simpler and faster than a `Map<Character, Integer>`.
- Don't key a map by a mutable object or one without `equals`/`hashCode`. See [equals-and-hashcode](equals-and-hashcode.md).

## Common mistakes
- `map.get(k)` returns `null` for a missing key, and unboxing it (`int n = map.get(k);`) throws a `NullPointerException`.
  Use `getOrDefault`.
- Assuming `HashMap` iteration order is stable or sorted.
- **Returning your internal map** from a getter, so callers can modify it. Portfolio tests
  `getStocks_modifyingMapPassedToConstructor_doesntChangeInternalRepresentation`: copy defensively
  (`new HashMap<>(input)`) in the constructor and return a copy or an unmodifiable view.
- Modifying a map while iterating over it with for-each throws a `ConcurrentModificationException`. Use `entrySet().removeIf(...)`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 05 Mocks/Portfolio**: a `Map` of stock → quantity; removing the last unit removes the key; defensive
  copies. **ATA 05 GroupWork/RackMonitor**: commented hint `// Map<Server, Integer> rack1ServerUnits;` and incident
  de-duplication with a `Set`.
- [ACTIVITY] **ATA 10 GettingStarted/Coins**: "Find all the pairs of values that add up to the provided balance" (the
  classic Set/Map complement lookup). **ATA 10 ExpandingWindow/*** uses frequency maps inside a window. See the local
  lesson [hash lookup](../modules/10-ata-code-puzzles-set-one/01-pre-hash-lookup.md).
- [ACTIVITY] **ATA 17 Drills**, **Streams/ListProcessing**, and **ATA 18 DistinctElements/ThreeSum** all lean on
  `HashSet` for distinctness.

## Check yourself
1. What does `map.put(k, v2)` do if `k` already maps to `v1`?
2. Why can `int n = counts.get("zebra");` crash?
3. You need ids in the order they arrived, without duplicates. Which `Set`?
4. What must a class implement to work as a `HashMap` key? As a `TreeMap` key?
5. How does a `Set` turn "find two numbers that sum to target" from O(n²) into O(n)?

<details><summary>Answers</summary>

1. It replaces `v1` with `v2` (and returns `v1`).
2. `get` returns `null` for a missing key, and auto-unboxing `null` to `int` throws a `NullPointerException`.
3. `LinkedHashSet`.
4. `HashMap` needs consistent `equals` and `hashCode`. `TreeMap` needs `Comparable` (or a `Comparator` passed to the map).
5. For each `x`, check `set.contains(target - x)` in O(1), then add `x`. That's one pass instead of nested loops.
</details>
