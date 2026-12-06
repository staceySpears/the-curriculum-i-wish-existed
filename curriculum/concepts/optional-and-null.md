---
repo: ata-week-2 SubscribeAndSave (null-returning DAOs, first); ata-week-25 Optionals/*; ata-week-28 (CacheClient returns Optional)
activity: 02 SubscribeAndSave; 17 Optionals/ProductInventory, Optionals/Publisher, Streams/ListProcessing; 19 Leaderboard
concepts: [C55, C54]
gap_types: [Definitional, Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Null-handling strategy, and `Optional`
**Source:** ATA 02 DAOs returning `null`; ATA 17 Optionals/Publisher (refactors null checks into `Optional`) · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff, Conceptual bridge

## The problem it solves
`null` means "no value", but nothing in a method's signature says it might return one. Callers forget to check, and a
`NullPointerException` surfaces three calls later, far from the cause. A codebase needs a **policy** for "nothing here",
and `Optional` puts that possibility in the type where the compiler and reader can see it.

## Definition
Four ways to represent absence, and when to use each:

| Situation | Return | Why |
|---|---|---|
| Single value that may legitimately be missing ("find by id") | `Optional<T>` | absence is visible in the signature |
| Collection with no results | **empty collection** | callers can loop without checks |
| Absence is a caller error or broken invariant | throw an exception | it shouldn't happen, so fail loudly |
| Field, parameter, or internal variable | `null` allowed, but document it | `Optional` isn't meant for fields/params |

**`Optional<T>` API:** `Optional.of(x)` (x must be non-null), `Optional.ofNullable(x)`, `Optional.empty()`;
`isPresent()`/`isEmpty()`; `orElse(default)`, `orElseGet(() -> …)`, `orElseThrow(() -> …)`; `map(f)`,
`flatMap(f)`, `filter(p)`; `ifPresent(consumer)`.

## Mental model
`Optional` is a **box that might be empty**, and the label on the box says so. You can't use what's inside without first
deciding what to do if it's empty. `map` means "if there's something in the box, transform it, otherwise stay empty".

## Minimal example
```java
public Optional<Customer> findByEmail(String email) {
    return Optional.ofNullable(customersByEmail.get(email));
}

String greeting = findByEmail("ada@example.com")
        .map(Customer::getFirstName)                 // Optional<String>
        .map(name -> "Welcome back, " + name)
        .orElse("Welcome!");

Customer c = findByEmail(email)
        .orElseThrow(() -> new CustomerNotFoundException(email));

public List<Order> ordersFor(String customerId) {
    List<Order> found = ordersByCustomer.get(customerId);
    return found == null ? Collections.emptyList() : found;   // never null
}
```

## When to use it
- `Optional` as the **return type** of lookups that may find nothing.
- Chaining `map`/`orElse` instead of nested `if (x != null)` checks.
- Empty collections, never `null` collections.

## When NOT to use it / alternatives
- **Not** for fields, method parameters, or collection elements (`List<Optional<T>>`). It adds allocation and noise.
- Don't call `get()` without checking. That's a `NullPointerException` with a new name (`NoSuchElementException`).
- Performance-critical inner loops may avoid `Optional` allocation.
- When absence means a bug, throw instead.

## Common mistakes
- `Optional.of(maybeNull)` throws immediately. Use `ofNullable`.
- `if (opt.isPresent()) { return opt.get(); } else { … }` is just `orElse`/`orElseGet`, written the long way.
- Returning `null` from a method declared to return `Optional`. That defeats the purpose.
- `orElse(expensiveCall())` runs `expensiveCall()` even when a value is present. Use `orElseGet(() -> expensiveCall())`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 SubscribeAndSave**: storage and DAO methods return `null` for not-found, and `IllegalArgumentException`
  covers bad input (`SubscriptionFileStorage.updateSubscription` documents both). That's a mixed policy with no
  explanation (trap C55).
- [ACTIVITY] **F21**'s filter tests (`…_NoActiveFound`, `…_EmptyList`) expect empty lists: the collection rule.
- [ACTIVITY] **ATA 17 Optionals/ProductInventory** and **Optionals/Publisher**: rewrite null-checking code with
  `Optional`. *Bridge B07:* week-2-style null checks become week-25 `Optional` chains. **ATA 17 Streams/ListProcessing**
  handles null/empty input lists.
- [ACTIVITY] **ATA 19 AdvancedCaching/Leaderboard**: the Redis `CacheClient.getValue` returns `Optional` ("get as
  `Optional`"), because a cache miss is a normal, expected absence.

## Check yourself
1. `findById` may find nothing. What should it return, and why not `null`?
2. What's the difference between `orElse(x())` and `orElseGet(() -> x())`?
3. A method returns `List<Order>`. What should it return when there are no orders?
4. Why is a cache miss represented as `Optional.empty()` rather than an exception?

<details><summary>Answers</summary>

1. `Optional<T>`. It shows in the signature that absence is possible and forces the caller to handle it.
2. `orElse` evaluates `x()` every time. `orElseGet` calls it only when the Optional is empty.
3. An empty list (`Collections.emptyList()` or `List.of()`), never `null`.
4. A miss is an expected, frequent outcome, not an error. Exceptions are for exceptional conditions and are expensive.
</details>
