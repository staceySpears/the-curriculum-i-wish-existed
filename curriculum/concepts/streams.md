---
repo: ata-week-25 (Streams/FileValidator, Streams/ListProcessing, Streams/Drills, Groupwork)
activity: 17 FileValidator, ListProcessing, Drills, Groupwork
concepts: [C52, C53, C76]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Streams and collectors (and code golf vs readability)
**Source:** ATA 17 Streams/Drills ("Convert the following methods from using for loops to using Streams."); ATA 17 Groupwork ("Golf score: 10 Par: 4 Your score:") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Tradeoff, Conceptual bridge

## The problem it solves
Lots of code is the same loop shape: filter some items, transform them, then sort, count, or group them. Written as loops,
the *what* is buried in index variables and temporary lists. A **stream** pipeline states the steps directly
(`filter → map → sorted → collect`), and you can read it top to bottom like a recipe.

## Definition
- **Stream:** a one-shot sequence of elements that you process with a pipeline. It doesn't store data or modify its source.
- **Pipeline = source → intermediate ops → one terminal op.**
  - **Sources:** `list.stream()`, `Stream.of(...)`, `Arrays.stream(arr)`, `IntStream.range(0, n)`.
  - **Intermediate** (lazy, return a stream): `filter(Predicate)`, `map(Function)`, `flatMap`, `distinct`, `sorted()` /
    `sorted(Comparator)`, `limit(n)`, `skip(n)`, `peek`.
  - **Terminal** (trigger execution): `collect(...)`, `forEach`, `count`, `findFirst`/`findAny` (return `Optional`),
    `anyMatch`/`allMatch`/`noneMatch`, `min`/`max`, `reduce`, `toList()` (Java 16+).
- **Laziness:** nothing runs until the terminal op. Elements flow through one at a time, so `filter(...).findFirst()` stops
  early.
- **Collectors:** `Collectors.toList()`, `toSet()`, `toMap(k, v)`, `joining(", ")`, `groupingBy(classifier)`,
  `groupingBy(classifier, counting())`, `averagingInt(...)`, `partitioningBy(predicate)`.
- **Primitive streams:** `mapToInt(...)` gives an `IntStream` with `sum()`, `average()`, `max()` (no boxing).
- **Code golf (C76):** solving something in the fewest characters. It's a fun exercise, but production code should
  optimize for the **reader**.

## Mental model
A stream is a **factory conveyor belt**. Items come off the source, pass stations (filter: reject, map: reshape,
sorted: reorder), and land in a bin at the end (the collector). Nothing moves until someone at the end starts the belt
(the terminal operation).

## Minimal example
```java
record Sale(String region, String rep, int amount) {}   // (records are Java 16+; use a class on Java 11)

List<String> topReps = sales.stream()
        .filter(s -> s.amount() >= 1_000)                      // keep big sales
        .sorted(Comparator.comparingInt(Sale::amount).reversed())
        .map(Sale::rep)
        .distinct()
        .limit(3)
        .collect(Collectors.toList());

Map<String, Long> salesPerRegion = sales.stream()
        .collect(Collectors.groupingBy(Sale::region, Collectors.counting()));

Map<String, Integer> totalPerRep = sales.stream()
        .collect(Collectors.groupingBy(Sale::rep, Collectors.summingInt(Sale::amount)));

int total = sales.stream().mapToInt(Sale::amount).sum();

Optional<Sale> firstHuge = sales.stream().filter(s -> s.amount() > 50_000).findFirst();

String csv = Stream.of("a", "b", "c").collect(Collectors.joining(","));   // "a,b,c"
```

## When to use it
- Filter, map, sort, and aggregate pipelines over collections.
- Grouping and counting (`groupingBy`), which would take many lines with loops and maps.
- When each step is a short, side-effect-free lambda or method reference.

## When NOT to use it / alternatives
- Logic with early `return`/`break` across complex conditions, or index-dependent logic (neighbors, windows). Loops are clearer.
- Side effects inside `map`/`filter`/`peek` (writing to databases, mutating lists). Use a loop or `forEach` at the end.
- `parallelStream()` by default. It's only worth it for large CPU-bound work with no shared state.
- Clever one-liners nobody can debug (see code golf).

## Common mistakes
- Forgetting the terminal operation, so nothing happens.
- Reusing a stream: "stream has already been operated upon or closed".
- Mutating an outside list inside the pipeline instead of collecting.
- `Collectors.toMap` with duplicate keys throws `IllegalStateException`. Supply a merge function.
- Calling `.get()` on `findFirst()` without handling empty ([optional-and-null](optional-and-null.md)).
- Using `sorted()` on objects that aren't `Comparable` ([comparable-and-comparator](comparable-and-comparator.md)).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 17 Streams/FileValidator**: one method per stage, "Create a stream from the given List", "Makes all
  elements in stream lowercase", "Filters out all files in a stream with 'draft' in their name", "Filters out all hidden
  files… that start with a period", "Sorts all elements… in the natural order", "Collects the stream as a List" (each
  "PARTICIPANTS: Complete this method"). The pipeline is built literally, step by step.
- [ACTIVITY] **ATA 17 Streams/ListProcessing**: "only the file names for .txt or .md files, all lowercase and sorted
  alphabetically" (`List`), ".java files, with each file capitalized" (`Set`), and sort-then-submit to
  `ProjectServerManager.submitToProject()` (terminal `forEach` with a side effect).
- [ACTIVITY] **ATA 17 Streams/Drills**: "Convert the following methods from using for loops to using Streams", Collectors
  drills ("You may need to explore the Collectors javadoc"), and Trader/Transaction questions ("Do NOT modify the Trader or
  Transaction data").
- [ACTIVITY] **ATA 17 Groupwork** (code golf): methods annotated "Golf score: 10 Par: 4 Your score:". Shrink existing
  product-display code with streams and `Optional`, then discuss whether the shorter version is actually better (C76).
  **Flag:** Javadoc in this activity links to Amazon-internal URLs (`api.corp.amazon.com/…`, `drive-render.corp.amazon.com/…`).
  They're unreachable outside the original program, so ignore them.
- *Bridge B06:* every stream stage takes a functional interface. See
  [functional-interfaces-and-lambdas](functional-interfaces-and-lambdas.md).

## Check yourself
1. What are the three parts of a stream pipeline?
2. Why does `list.stream().filter(...).map(...);` (with nothing after it) do nothing?
3. Count words by first letter: which collector?
4. Name one situation where a plain loop beats a stream.
5. What's the risk of "code golf" in production code?

<details><summary>Answers</summary>

1. A source, zero or more intermediate operations, and exactly one terminal operation.
2. Intermediate operations are lazy, and only a terminal operation triggers processing.
3. `Collectors.groupingBy(w -> w.charAt(0), Collectors.counting())`.
4. Any of: index-based logic, early exit with complex conditions, or side effects with error handling per step.
5. Shorter code can be harder to read, review, and debug. Readability matters more than character count.
</details>
