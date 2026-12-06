---
repo: ata-week-5 (Inheritance/FlowerGarden); ata-week-4 (BigSpender); ata-week-7 (Cookies, RackMonitor); ata-week-12 (Recursion/LinkedList); ata-week-16 (KenzieGaming cache key)
activity: 04 FlowerGarden; 03 BigSpender; 05 Cookies, RackMonitor; 08 LinkedList; 12 KenzieGaming
concepts: [C25]
gap_types: [Definitional, Conceptual bridge, Debugging]
status: draft
---

# Object equality: `equals` and `hashCode`
**Source:** ATA 04 FlowerGarden and ATA 08 LinkedList (`HashCodeTest.java`) test it; ATA 05 Cookies tests `hashCode_sameObjects_sameHashcode` · **Tags:** [ADDED] · **Gap type:** Definitional, Conceptual bridge, Debugging

## The problem it solves
`==` on objects asks "**is this the same object in memory?**" Usually you want "**do these represent the same thing?**"
Two `Customer` objects with the same name and join date should count as equal. `HashMap`, `HashSet`, `List.contains`, and
JUnit's `assertEquals` all depend on that answer, and they get it from your class's `equals` and `hashCode`.

## Definition
- **`equals(Object o)`**: logical equality. The default (from `Object`) is the same as `==`.
- **`hashCode()`**: an `int` summary used by hash-based collections to pick a bucket.
- **The contract:**
  1. Reflexive (`a.equals(a)`), symmetric, transitive, and consistent over time. `a.equals(null)` is `false`.
  2. **If `a.equals(b)`, then `a.hashCode() == b.hashCode()`.** The reverse isn't required: different objects may
     share a hash (a *collision*).
- **Override both or neither.** Use the same fields in both.

## Mental model
`hashCode` is the **drawer number**. `equals` is **checking each item in that drawer**. `HashSet.contains(x)` goes to
drawer `x.hashCode()` and then calls `equals` on each item in it. If two equal objects have different drawer numbers,
the set looks in the wrong drawer and says "not found".

## Minimal example
```java
public final class Isbn {
    private final String prefix;
    private final String number;
    // constructor, getters …

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;                         // same reference
        if (o == null || getClass() != o.getClass()) return false;
        Isbn other = (Isbn) o;
        return prefix.equals(other.prefix) && number.equals(other.number);
    }

    @Override
    public int hashCode() {
        return Objects.hash(prefix, number);                // same fields as equals
    }
}

Set<Isbn> seen = new HashSet<>();
seen.add(new Isbn("978", "0134685991"));
seen.contains(new Isbn("978", "0134685991"));   // true, but only because BOTH are overridden
```
Your IDE can generate both (IntelliJ: *Code → Generate → equals() and hashCode()*). That's fine; just know what the
generated code does.

## When to use it
- Value-like classes (models, DTOs, keys) that get compared, put in sets, used as map keys, or checked with `assertEquals`.
- Any class used as a **cache key** or for **de-duplication**.

## When NOT to use it / alternatives
- Entities whose identity *is* the object (a live connection, a running thread) should keep the default identity equality.
- Don't include mutable fields if the object will sit in a `HashSet`/`HashMap` while those fields change.
- In Java 16+, a `record` generates correct `equals`/`hashCode` for you. The boot camp's Java 11 doesn't have records.

## Common mistakes
- **Overriding `equals` but not `hashCode`.** `assertEquals` passes, but `HashSet` and `HashMap` misbehave.
- `public boolean equals(Customer c)` *overloads* instead of overriding (the parameter must be `Object`). Add `@Override`
  and the compiler catches it.
- Using `==` to compare `String` or other object fields inside `equals`.
- `instanceof` vs `getClass()`: `instanceof` lets a subclass equal its parent, which can break symmetry. The boot camp's
  tests (`equals_differentClass_isFalse`) expect the `getClass()` style.
- Mutating a field that feeds `hashCode` while the object is in a set. It's now in the wrong drawer and can't be found or
  removed.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 03 BigSpender**: `CustomerTest`, `CustomerTotalSpendTest`, and `CustomerServiceSpendTest` have a full
  `equals` battery (`equals_inputObjectNull_returnsFalse`, `…DifferentType…`, `…sameObject…`, `…equalAttributes…`).
- [ACTIVITY] **ATA 04 Inheritance/FlowerGarden**: `equals_sameKindSameColorationDifferentPlanting_isFalse`. Which fields
  count toward equality is a design decision, and the tests encode it.
- [ACTIVITY] **ATA 05 HandlingExceptions/Cookies**: `hashCode_sameObjects_sameHashcode` is the first test of the
  equals→hashCode rule. **ATA 05 GroupWork/RackMonitor**: an "immutable record of a problem with a server. Allows us to
  'dedupe' incidents", which works only with correct equals/hashCode in a `Set`.
- [ACTIVITY] **ATA 08 Recursion/LinkedList**: `HashCodeTest.java` (`hashCode_equalObjects_equalHashCode`,
  `hashCode_differentLengthLists_unequalHashCode`) has you implement both for a recursive structure.
- [ACTIVITY] **ATA 12 KenzieGaming**: objects used as cache keys. *Bridge B02:* a broken `hashCode` means 0% cache hits.
  See [caching](caching.md).

## Check yourself
1. What does `==` compare for objects? What does the default `equals` compare?
2. State the one rule that links `equals` and `hashCode`.
3. You override only `equals`. Which still works, `assertEquals(a, b)` or `set.contains(b)` after `set.add(a)`? Why?
4. Why must the parameter of `equals` be `Object`?
5. Two unequal objects have the same hash code. Is that a bug?

<details><summary>Answers</summary>

1. Both compare references (same object in memory).
2. Equal objects must have equal hash codes.
3. `assertEquals` works because it only calls `equals`. `contains` usually fails: `b` hashes to a different bucket, so
   `equals` is never called.
4. Otherwise you've overloaded instead of overriding, and collections (which call `equals(Object)`) never use your method.
5. No, that's a collision. It's legal, but lots of collisions slow hash collections down.
</details>
