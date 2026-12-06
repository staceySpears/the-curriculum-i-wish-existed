---
repo: datastruct-activity-dynamic-arrays (first use); ata-week-4 onward
activity: F17 (ArrayList<String>); ATA 03 List<UserPageVisit>, 08 LinkedList Node<T>, 10 puzzles Node<T>, every DAO
concepts: [C32]
gap_types: [Definitional, Assumed prerequisite]
status: draft
---

# Generics
**Source:** assumed from F17 (`ArrayList<String>`) on; never taught in the repos · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite

## The problem it solves
A list class shouldn't have to be written once for Strings, again for Integers, again for Orders. But a list of
"anything" (`Object`) lets you put a `Dog` into your list of `Order`s, and you only find out when a cast fails at
runtime. **Generics** let one class work for any type while the compiler still checks you use it consistently.

## Definition
- A **type parameter** is a placeholder type in angle brackets: `class Box<T> { T value; }`.
- A **parameterized type** fills it in: `Box<String>`, `List<Order>`, `Map<String, Integer>`.
- **Diamond:** `new ArrayList<>()` lets the compiler infer the type argument from the left-hand side.
- **Generic method:** `static <T> T first(List<T> xs)`.
- **Bounded type:** `<T extends Comparable<T>>` means T must be comparable, so you can call `compareTo` on it.
- **Wildcards:** `List<? extends Number>` (read numbers from it), `List<? super Integer>` (put Integers into it).
- Generics only take **reference types**: `List<int>` is illegal. Use `List<Integer>` (autoboxing converts).
- **Type erasure:** at runtime the type argument is gone (`List<String>` and `List<Integer>` are both just `List`).

## Mental model
`T` is a **blank on a form** that the user of the class fills in once. After that the compiler makes every use agree
with what was written in the blank: no casts, no surprises.

## Minimal example
```java
public class Pair<A, B> {
    private final A first; private final B second;
    public Pair(A first, B second) { this.first = first; this.second = second; }
    public A getFirst() { return first; }
    public B getSecond() { return second; }
}

Pair<String, Integer> score = new Pair<>("Ada", 97);
int pts = score.getSecond();          // no cast needed

static <T extends Comparable<T>> T maxOf(List<T> items) {
    T best = items.get(0);
    for (T item : items) if (item.compareTo(best) > 0) best = item;
    return best;
}
maxOf(List.of(3, 9, 4));              // 9
maxOf(List.of("pear", "apple"));      // "pear"
```

## When to use it
- Always fill in type arguments on collections (`List<Order>`, never raw `List`).
- Write your own generic class when the logic truly doesn't care about the element type (a container, a cache, a
  result wrapper).

## When NOT to use it / alternatives
- Don't make a class generic "just in case". If it only ever holds `Order`, say `Order`.
- Deep wildcard puzzles (`Map<? super K, ? extends List<? extends V>>`) are a sign to simplify the API.
- When types share behavior rather than just being stored, an interface may fit better
  ([interfaces-and-abstract-classes](interfaces-and-abstract-classes.md)).

## Common mistakes
- Raw types (`List list = new ArrayList();`). They compile with a warning and lose all checking.
- `List<int>` → compile error. Use `Integer`.
- Assuming `List<Dog>` is a `List<Animal>`. It isn't (otherwise you could add a Cat). Use `List<? extends Animal>` for
  read-only use.
- `new T()` or `T[]` creation. Erasure makes these illegal.

## How it shows up in this boot camp
- [ACTIVITY] Used without introduction from **F17** (`ArrayList<String>`) onward. **F21** uses `ArrayList<StickyNote>`.
- [ACTIVITY] **ATA 03** `List<UserPageVisit>` and `Comparable<UserPageVisit>` (a generic interface). **ATA 08** and the
  **ATA 10** puzzles have a hand-rolled `Node<T>`.
- [ACTIVITY] Later: `Optional<T>` (ATA 17), `Function<BigDecimal, BigDecimal>` (ATA 12), Guava `LoadingCache<K, V>`
  (ATA 12), Spring Data `CrudRepository<T, ID>` (ATA 14+). All of them are generic types.

## Check yourself
1. What does the compiler gain from `List<Order>` over a raw `List`?
2. Why is `List<int>` illegal, and what do you write instead?
3. What does `<T extends Comparable<T>>` let you do inside the method?
4. Why isn't `List<String>` assignable to `List<Object>`?

<details><summary>Answers</summary>

1. It rejects adding non-`Order`s and returns `Order` from `get` without a cast, so errors appear at compile time.
2. Type arguments must be reference types. Use `List<Integer>`; autoboxing converts `int`↔`Integer`.
3. Call `compareTo` on values of type `T`, because the bound guarantees the method exists.
4. If it were, you could add an `Integer` through the `List<Object>` view and break the `List<String>`.
</details>
