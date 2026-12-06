---
repo: ata-week-8
activity: Statics/Restaurant (also Statics/Fulfillment)
concepts: [C45]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Utility classes
**Source:** ATA 06 Statics/Restaurant (`StringValidator`: "Create a private constructor so StringValidator objects cannot be created.") · **Tags:** [ADDED] · **Gap type:** Contextual, Tradeoff

## The problem it solves
Some functions don't belong to any object: validating a string, converting units, formatting a price. They need no state.
Making callers write `new StringValidator().check(s)` creates pointless objects and suggests the class has state when it
doesn't. A **utility class** groups related **static** helpers and makes it impossible to create an instance.

## Definition
A utility class is:
1. `final` (it can't be subclassed),
2. with a **`private` constructor** (it can't be instantiated from outside),
3. and **only `static` methods** (and `static final` constants).

The JDK has many: `Math`, `Collections`, `Arrays`, `Objects`. See [static-and-constants](../../concepts/static-and-constants.md)
for `static` itself.

## Mental model
A utility class is a **labeled toolbox**, not a machine. You don't build a toolbox before using a screwdriver. You
reach in and use `StringValidator.greaterThanMaxLength(...)` directly.

## Minimal example
```java
public final class Temperatures {
    private Temperatures() { }                         // no instances

    public static final double ABSOLUTE_ZERO_C = -273.15;

    public static double toFahrenheit(double celsius) {
        return celsius * 9 / 5 + 32;
    }

    public static void requirePhysical(double celsius) {
        if (celsius < ABSOLUTE_ZERO_C) {
            throw new IllegalArgumentException("Below absolute zero: " + celsius);
        }
    }
}

double f = Temperatures.toFahrenheit(21.0);           // called on the class
```

## When to use it
- Pure, stateless helpers used in many places: validation, formatting, conversions, math.

## When NOT to use it / alternatives
- Behavior that needs **dependencies** (a DAO, a clock, a config value): make it an instance class and inject it.
  Static calls can't be swapped for mocks ([mocking](../../concepts/mocking.md)), which makes callers harder to test.
- Helpers used by only one class: a `private static` method inside that class is enough.
- A utility class that keeps growing ("`Utils` with 80 methods") is a sign the methods belong on real domain objects.

## Common mistakes
- Forgetting the private constructor, so Java adds a public default one and anyone can write `new StringValidator()`.
- Adding mutable `static` fields (hidden global state shared across tests and threads).
- Static methods that call databases or the network, which become untestable without heavy tools (`mockStatic`).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 06 Statics/Restaurant**: `public final class StringValidator` with `private StringValidator() {}` and
  static `containsForbiddenWord` / `greaterThanMaxLength`, which throw a custom `InvalidStringException`
  ([exceptions](../../concepts/exceptions.md)).
- [ACTIVITY] **ATA 06 Statics/Fulfillment**: a static `validateBoxDimensions` that introspection tests check is `static` and
  `public` ([test-types](../../concepts/test-types.md)).
- Later: **ATA 10 MazeRunner** ("Private constructor, as all methods are static.").

## Check yourself
1. What three things make a class a utility class?
2. Why make the constructor private?
3. Why shouldn't a method that reads from DynamoDB be a static utility?
4. Name two JDK utility classes.

<details><summary>Answers</summary>

1. It's `final`, has a private constructor, and has only static members.
2. To prevent pointless instances and to signal that the class has no state.
3. Static calls can't be replaced with mocks or injected alternatives, so callers become hard to unit-test.
4. Any two of `Math`, `Collections`, `Arrays`, `Objects`.
</details>
