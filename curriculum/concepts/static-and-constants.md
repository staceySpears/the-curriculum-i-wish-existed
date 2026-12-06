---
repo: design-activity-oop-statics-constants (first); ata-week-8 Statics/*
activity: F20 Main (HUNT_DAYS, MAX_DAYS), F21 MESSAGE_1..3; ATA 06 Fulfillment, Restaurant, ShippingBoxes
concepts: [C44]
gap_types: [Definitional, Contextual, Tradeoff]
status: draft
---

# `static` members and `static final` constants
**Source:** F20 Main ("Declare Constants Here"); ATA 06 Statics/* · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff

## The problem it solves
Some values and behaviors belong to the **class as a whole**, not to any one object: the number of days in the trip,
a counter of how many boxes were created, a validation function that needs no state. Magic numbers scattered through
the code (`if (day % 3 == 0)`) hide what they mean and must be changed in many places.

## Definition
- A **`static` field** has one copy shared by all instances (and exists even with zero instances).
- A **`static` method** belongs to the class. It has no `this`, so it can't use instance fields directly.
- A **constant** is `static final`: one copy that can't be reassigned. By convention it's named `UPPER_SNAKE_CASE`.
  ```java
  public static final int MAX_DAYS = 60;
  ```
- **Static initialization** runs once, when the class is first used.

## Mental model
Instance fields are **written on each cookie**. Static fields are **written on the cookie cutter**: every cookie sees
the same value, and changing it changes it for all of them.

## Minimal example
```java
public class Ticket {
    public static final double SERVICE_FEE = 2.50;   // constant: named, single source of truth
    private static int issuedCount = 0;              // shared counter
    private final int number;                        // per-object

    public Ticket() {
        issuedCount++;
        this.number = issuedCount;
    }

    public static int getIssuedCount() { return issuedCount; }   // no object needed
    public static double priceWithFee(double base) { return base + SERVICE_FEE; }
}

new Ticket(); new Ticket();
Ticket.getIssuedCount();        // 2
Ticket.priceWithFee(10);        // 12.5
```

## When to use it
- Named constants for any number or string with meaning (limits, rates, messages, URLs).
- Pure functions that need no object state (`Math.max`, validators). See ATA 06's utility-classes lesson.
- Factory methods (`Ticket.of(...)`, [creational-patterns](creational-patterns.md)).

## When NOT to use it / alternatives
- **Mutable static state** (`static int counter`, `static List<…> cache`) is shared by everything, persists across
  tests, and is unsafe with multiple threads. Prefer an instance passed in via dependency injection
  ([dependency-injection](dependency-injection.md)).
- Static methods can't be overridden polymorphically, and calls to them are hard to replace with mocks in tests
  ([mocking](mocking.md)). Keep behavior that might vary as instance methods.
- A group of related constants is often better as an `enum` ([enums](enums.md)).

## Common mistakes
- Making a field `static` by accident, so all objects share one value. Classic symptom: every Traveler has the same name.
- Calling an instance method from `static main` without an object ("non-static method cannot be referenced from a
  static context"). The fix is to create an object, not to make everything `static`.
- Tests that pass alone but fail together because a static field kept state from a previous test.
- `final` on a mutable object (`static final List`) doesn't make its contents constant.

## How it shows up in this boot camp
- [ACTIVITY] **F20**: "Declare Constants Here", then constants such as `HUNT_DAYS` used with modulo: "Check if hunting
  day - use modulo math to see if HUNT_DAYS divides evenly into totalDays", and "Check after MAX_DAYS loop if the
  wagon made it to Oregon". The repo's title calls this activity "Inheritance and Statics and Constants".
- [ACTIVITY] **F21**: "You can use these constant values for test messages" — `MESSAGE_1`…`MESSAGE_3` as
  `public static final String`.
- [ACTIVITY] **F24**: `BookRequest` says "base URL is set as constant". The Logger keeps a "static Singleton instance".
- [ACTIVITY] **ATA 06 Statics**: Fulfillment makes `validateBoxDimensions` `public static`, and tests introspect the
  modifier. Restaurant builds a non-instantiable utility class with static methods and constants. ShippingBoxes combines
  an instance id with a statically generated UUID.

## Check yourself
1. Every `Traveler` prints the same name, which is whichever was created last. What's the likely bug?
2. Why `UPPER_SNAKE_CASE` for constants?
3. Why can't a static method use `this`?
4. Give one reason mutable static state makes testing harder.

<details><summary>Answers</summary>

1. `name` is declared `static`, so it's one shared field overwritten by each constructor.
2. Convention: the reader sees at a glance that the value is a fixed, class-level constant.
3. It isn't called on any object, so there's no "this" object.
4. State leaks between tests (order-dependent results), and it can't be replaced per test the way an injected instance
   can.
</details>
