---
repo: design-assessment-oop (first); ata-week-4 GroupActivity/BigSpender; ata-week-8 GroupActivity/AmazonScout
activity: F21 Priority; ATA 03 BigSpender (ServiceType), 04 FlowerGarden, 06 AmazonScout (NavigationStep), 07 unit-two
concepts: [C33]
gap_types: [Definitional, Contextual]
status: draft
---

# Enums
**Source:** F21 `enum Priority { LOW, MEDIUM, HIGH }`; ATA 06 AmazonScout · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual

## The problem it solves
A value that can only be one of a fixed few things (priority, direction, service type) stored as a `String` or `int`
lets typos (`"HIHG"`) and impossible values (`priority = 7`) compile. Enums make the allowed set a type, so the
compiler rejects anything else.

## Definition
An **enum** is a class with a fixed set of named instances:
```java
enum Priority { LOW, MEDIUM, HIGH }
Priority p = Priority.HIGH;
```
- Compare with `==`. Each constant is a single object.
- Built-ins: `values()` (all constants, in declaration order), `valueOf("HIGH")`, `name()`, `ordinal()`.
- Enums can have **fields, constructors, and methods**, and each constant can override a method.
- Enums work in `switch`, and `EnumMap`/`EnumSet` are efficient collections keyed by them.

## Mental model
An enum is a **drop-down menu baked into the type system**: you can only pick what's on the menu, and each menu item
can carry its own data and behavior.

## Minimal example
```java
public enum Direction {
    NORTH("N"), EAST("E"), SOUTH("S"), WEST("W");

    private final String code;
    Direction(String code) { this.code = code; }
    public String getCode() { return code; }

    public Direction opposite() {
        switch (this) {
            case NORTH: return SOUTH;
            case SOUTH: return NORTH;
            case EAST:  return WEST;
            default:    return EAST;
        }
    }
}

Direction d = Direction.valueOf("EAST");
d.opposite();               // WEST
for (Direction x : Direction.values()) System.out.print(x.getCode());   // NESW
```

## When to use it
- A closed set known at compile time: statuses, categories, directions, roles.
- When each value needs associated data (a label, a rate) or behavior (an `opposite()`).

## When NOT to use it / alternatives
- The set changes at runtime or comes from a database or admin screen (product categories added weekly) → store it as
  data, not as an enum.
- Don't rely on `ordinal()` for meaning or storage. Reordering the constants changes it. Store `name()` or an explicit
  code.
- Two values (on/off) → `boolean` may be enough, unless a third value is coming.

## Common mistakes
- `Priority.valueOf("high")` → `IllegalArgumentException` (it's case-sensitive and must match exactly). Normalize input
  first.
- Persisting `ordinal()`.
- Comparing enum `name()` strings instead of the constants.
- A package-private enum (`enum Priority` with no `public`) used outside its package. [ACTIVITY] F21's `Priority` is
  declared with no modifier, which works only because everything is in `com.kenzie.library`.

## How it shows up in this boot camp
- [ACTIVITY] **F21**: `enum Priority { LOW, MEDIUM, HIGH }`. The test `enumPriorityDefined` checks it exists, and
  `getPriorityNotes(list, Priority.HIGH)` filters by it.
- [ACTIVITY] **ATA 03 BigSpender**: an AWS `ServiceType` enum used in sorting customer spend. **ATA 04 FlowerGarden**
  and the **ATA 07** project also use enums.
- [ACTIVITY] **ATA 06 GroupActivity/AmazonScout**: generate a round-trip route by reversing a list of `NavigationStep`
  enums (`reverseNavigation`). That needs each step's opposite, which is the `opposite()` pattern above.

## Check yourself
1. Why is `Priority` safer than `String priority`?
2. What does `Priority.values()` return, and in what order?
3. Why shouldn't you save `ordinal()` to a database?
4. When would a fixed list of categories *not* be a good enum?

<details><summary>Answers</summary>

1. Only `LOW`, `MEDIUM`, `HIGH` compile. Typos and invalid values are rejected at compile time.
2. An array of all constants in declaration order: `[LOW, MEDIUM, HIGH]`.
3. Inserting or reordering constants changes the numbers, and stored data then silently means something else.
4. When the list is edited at runtime or by non-developers. Then it's data and belongs in storage.
</details>
