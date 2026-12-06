---
repo: datastruct-activity-creating-classes (first); datastruct-assessment-classes; design-activity-oop-abstraction; design-assessment-oop (toString)
activity: F14 Dice, F15 Account, F19 Clock/ToDoList/Wallet, F21 Note, F24 LibraryBook; every ATA activity
concepts: [C19, C113]
gap_types: [Definitional, Contextual, Assumed prerequisite]
status: draft
---

# Classes and objects
**Source:** F14 Dice, F15 Account, F19 Clock · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Assumed prerequisite

## The problem it solves
With only variables and static methods, data and the rules about it drift apart: a `balance` variable here, a
`withdraw` method there, and nothing stopping anyone setting `balance = -500`. Once you have *many* accounts, you're
juggling parallel arrays. A **class** bundles data with the behavior that's allowed to touch it, and you can make as
many **objects** of it as you need.

## Definition
- A **class** is a blueprint: **fields** (state), **constructors** (how to create one validly), and **methods**
  (behavior).
- An **object** (instance) is one thing built from the blueprint with `new`. Each object has its own copy of the
  fields.
- A **constructor** has the class's name and no return type. If you write none, Java supplies a no-arg one. Once you
  write any, it doesn't.
- **`this`** means "the object this method is running on". `this.name = name` copies a parameter into a field.
- **Instance method** vs **`static` method**: an instance method needs an object (`die.roll()`). A static one doesn't
  (`Math.max(a, b)`).
- **`toString()`** is inherited from `Object`. Override it to control what `System.out.println(obj)` shows
  (otherwise you get `Dice@4e25154f`).

## Mental model
Class = **cookie cutter**, object = **cookie**. Each cookie has its own sprinkles (field values). The cutter defines
what shape every cookie has and what you can do with it. A variable of a class type holds a **reference** (an
address), not the object itself. Two variables can point to the same cookie.

## Minimal example
```java
public class Counter {
    private final String label;   // fields
    private int count;

    public Counter(String label) {          // constructor
        this.label = label;
        this.count = 0;
    }

    public void increment() { count++; }    // instance method
    public int getCount() { return count; }

    @Override
    public String toString() { return label + ": " + count; }
}

Counter clicks = new Counter("clicks");
Counter views  = new Counter("views");
clicks.increment(); clicks.increment(); views.increment();
System.out.println(clicks);   // clicks: 2
System.out.println(views);    // views: 1   — separate state
Counter alias = clicks;
alias.increment();
System.out.println(clicks);   // clicks: 3  — same object
```

## When to use it
- Whenever data and the rules about it belong together (an account and its balance rules).
- When you need many independent instances of something.
- To give a concept a name in your code: `Destination`, `Order`, and `Card` read better than `String[]`.

## When NOT to use it / alternatives
- Stateless helper functions → a utility class of `static` methods (ATA Module 06 local lesson on utility classes).
- Pure data carriers with no behavior → still classes, but treat them as DTOs/models ([dtos-and-models](dtos-and-models.md)).
  Modern Java has `record` for this.
- Don't make a class per noun in the problem. Make one when it owns state *and* rules.

## Common mistakes
- Forgetting `new`, then calling a method on `null` → `NullPointerException`.
- A constructor parameter shadowing a field (`name = name;` does nothing). Use `this.name = name`.
- Writing a parameterized constructor, then calling `new Thing()`, which no longer exists.
- Static fields where each object needs its own value (all objects then share one).
- Printing an object without overriding `toString`.

## How it shows up in this boot camp
- [ACTIVITY] **F14**: "define class variables here … define class methods here" in `Dice` (`roll`, `getTotal`). `Main`
  then rolls 1000 times. The class holds state, and `main` only coordinates.
- [ACTIVITY] **F15**: `Account` with "create class instance variables here", three overloaded constructors, and
  `transferBetween`: "If the source account does not have enough money, then neither account should be changed."
  That rule only works if the account controls its own balance (see [encapsulation](encapsulation.md)).
- [ACTIVITY] **F19** gives you only tests (`canCreateDefaultClock`, `canCreateClock`, …). The class shape is inferred
  from them, including "incorrect values leads to default values".
- [ACTIVITY] **F21** NoteTest: `canConvertNoteToString` / `canConvertStickyNoteToString` ("Override the default
  toString() method to return a formatted String which contains both the priority and the message"). **F24**
  `LibraryBook` must override `toString` so printing the list works.
- [ACTIVITY] From **ATA 01** on, every activity assumes this card; nothing in ATA defines it.

## Check yourself
1. What's the difference between a class and an object?
2. A class declares only `public Dice(int sides)`. Does `new Dice()` compile?
3. `Counter a = new Counter("x"); Counter b = a; b.increment();`. What is `a.getCount()`?
4. Why does `System.out.println(account)` print something like `Account@1b6d3586`, and how do you fix it?

<details><summary>Answers</summary>

1. A class is the definition (fields, constructors, methods). An object is one instance created from it with its own
   field values.
2. No. Declaring any constructor removes the default no-arg one.
3. 1. `a` and `b` refer to the same object.
4. That's `Object.toString()` (class name + hash). Override `toString()` to return a meaningful description.
</details>
