---
repo: design-assessment-package (Singleton, first); ata-week-2 GroupWork/SubscribeAndSave (Builder); ata-week-5 Inheritance/VisitorLogs (Factory)
activity: F24 Logger; ATA 02 SubscribeAndSave, 04 VisitorLogs (VisitFactory)
concepts: [C117, C46, C38]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Creational patterns: Singleton, Factory, Builder
**Source:** F24 Logger ("static Singleton instance of Logger - there can be only one"); ATA 04 `VisitFactory`; ATA 02 builders · **Tags:** [ADDED] · **Gap type:** Definitional, Tradeoff, Conceptual bridge

## The problem it solves
`new SomeClass(a, b, c, d, e, f)` isn't always enough:
- some things must exist **only once** (one logger writing one file) → **Singleton**;
- the caller shouldn't have to know **which subclass** to create → **Factory**;
- an object has **many optional fields**, and a 9-argument constructor is unreadable → **Builder**.

## Definition
- **Singleton:** a class that guarantees one instance and gives global access to it. It has a private constructor and
  a `static getInstance()`.
- **Factory method:** a (usually static) method that decides which concrete class to instantiate and returns it as a
  common supertype.
- **Builder:** a helper object with chained setter-like methods and a final `build()`, which validates and creates
  the target object.

## Mental model
- Singleton = **the one office printer** everyone sends jobs to.
- Factory = **a restaurant kitchen**: you order "pasta"; you don't pick the pan.
- Builder = **a sandwich order form**: tick the options you want, then hand it in.

## Minimal example
```java
// Singleton
public final class AppConfig {
    private static final AppConfig INSTANCE = new AppConfig();
    private AppConfig() { }                       // nobody else can call new
    public static AppConfig getInstance() { return INSTANCE; }
}

// Factory
public static Shape shapeFor(String kind, double size) {
    switch (kind) {
        case "circle": return new Circle(size);
        case "square": return new Square(size);
        default: throw new IllegalArgumentException("unknown shape: " + kind);
    }
}

// Builder
public class Pizza {
    private final String size; private final boolean extraCheese; private final List<String> toppings;
    private Pizza(Builder b) { size = b.size; extraCheese = b.extraCheese; toppings = List.copyOf(b.toppings); }
    public static class Builder {
        private String size = "M"; private boolean extraCheese; private final List<String> toppings = new ArrayList<>();
        public Builder size(String s) { size = s; return this; }
        public Builder extraCheese() { extraCheese = true; return this; }
        public Builder topping(String t) { toppings.add(t); return this; }
        public Pizza build() { return new Pizza(this); }
    }
}
Pizza p = new Pizza.Builder().size("L").topping("olive").extraCheese().build();
```

## When to use it
- **Singleton**: rarely, for genuinely process-wide resources with no per-test variation. Even then, prefer
  letting a DI container make "one instance" for you.
- **Factory**: creation logic depends on input or config, or you want to hide concrete classes.
- **Builder**: four or more parameters, many of them optional, or immutable objects you assemble step by step.

## When NOT to use it / alternatives
- **Singleton's cost:** it's global state. Tests can't substitute a fake, state leaks between tests, and hidden
  dependencies make code hard to reason about. *Bridge B18:* **dependency injection** solves "one shared instance"
  without the global ([dependency-injection](dependency-injection.md), ATA 02 and 11).
- A factory with one case is just a constructor.
- A builder for a 2-field object is noise. For pure data, consider a `record`.

## Common mistakes
- Lazy Singletons that aren't thread-safe (`if (instance == null) instance = new …` called from two threads).
- Forgetting the private constructor, so the "singleton" can be `new`ed.
- Builders that don't validate in `build()`, so invalid objects still get created.
- Factories that use `instanceof` chains on input objects. Polymorphism usually fits better.

## How it shows up in this boot camp
- [ACTIVITY] **F24**: `Logger` has a "static Singleton instance … there can be only one", and `BookRequest` says
  "Singleton instance - everyone uses the same logger". Task step 1: "Instantiate Singleton Logger object to log:
  'Process starting'".
- [ACTIVITY] **ATA 02 GroupWork/SubscribeAndSave** uses a Builder before any lesson names one (trap list, gaps.md).
- [ACTIVITY] **ATA 04 Inheritance/VisitorLogs**: return the right `Visit` subclass from `VisitFactory`.

## Check yourself
1. What two things make a class a Singleton?
2. Why is a Singleton hard to test around?
3. You add `Triangle`. With a factory, how many callers change?
4. A `Reservation` has 3 required and 6 optional fields. Constructor or builder? Why?

<details><summary>Answers</summary>

1. A private constructor and a static accessor returning the single instance.
2. Code reaches it globally, so a test can't inject a fake, and its state persists between tests.
3. None. Only the factory method changes.
4. A builder. Named, chained methods beat a 9-argument constructor, and `build()` can enforce the required fields.
</details>
