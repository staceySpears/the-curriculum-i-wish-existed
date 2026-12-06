---
repo: design-activity-oop-statics-constants (first); design-assessment-oop; ata-week-5 Inheritance/*, GroupWork/ShoppingAdvisor
activity: F20 Traveler/Hunter/Doctor, F21 Note/StickyNote; ATA 04 FlowerGarden, VisitorLogs, ShoppingAdvisor; 07 Employee extends User
concepts: [C36, C37, C73]
gap_types: [Definitional, Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Inheritance, polymorphism, and composition
**Source:** F20 Traveler/Hunter/Doctor; ATA 04 Inheritance/* · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff, Conceptual bridge

## The problem it solves
Several kinds of thing share most of their data and behavior but differ in a few ways. Every traveler eats; hunters
also hunt; doctors also heal. Copying the shared code into each class means fixing every bug three times. Writing
`if (type == HUNTER) … else if (type == DOCTOR)` everywhere means touching every one of those `if`s for each new kind.
Inheritance shares the common part. Polymorphism lets each kind supply its own version of a behavior, called through
one common type.

## Definition
- **Inheritance:** `class Hunter extends Traveler`. `Hunter` gets `Traveler`'s fields and methods and can add or
  override. Java allows **one** superclass. Every class ultimately extends `Object`.
- **`super(...)`** calls the parent constructor (it must be first). **`super.method()`** calls the parent's version.
- **Override:** a subclass redefines an inherited method with the same signature. Mark it `@Override` so the compiler
  checks you really are overriding.
- **Polymorphism (dynamic dispatch):** a variable of type `Traveler` can hold a `Hunter`. Calling
  `traveler.eat()` runs **the object's** version, chosen at runtime.
- **Casting:** `(Hunter) traveler` tells the compiler "trust me, it's a Hunter". It throws `ClassCastException` if
  it's wrong. Check with `instanceof`.
- **Composition:** a class *has* another object as a field and delegates to it, instead of *being* a subtype.

## Mental model
- Inheritance = **"is-a"**: a Hunter *is a* Traveler. If the sentence sounds wrong, inheritance is wrong.
- Composition = **"has-a"**: a Wagon *has* passengers.
- Polymorphism = **one remote, many TVs**: the caller presses `eat()`. Which TV it is decides what happens.

## Minimal example
```java
abstract class Shape {
    abstract double area();
    public String describe() { return getClass().getSimpleName() + " with area " + area(); }
}
class Circle extends Shape {
    private final double r;
    Circle(double r) { this.r = r; }
    @Override double area() { return Math.PI * r * r; }
}
class Square extends Shape {
    private final double side;
    Square(double side) { this.side = side; }
    @Override double area() { return side * side; }
}

List<Shape> shapes = List.of(new Circle(1), new Square(2));
for (Shape s : shapes) System.out.println(s.describe());   // each uses its own area()

// Composition instead of inheritance:
class Logger { void log(String m) { System.out.println(m); } }
class OrderService {
    private final Logger logger = new Logger();             // has-a
    void place() { logger.log("placed"); }
}
```

## When to use it
- A true is-a relationship where subclasses honor everything the parent promises (a `Square` works anywhere a `Shape`
  is expected). This is the **Liskov substitution principle**.
- Shared behavior with a few varying steps → abstract parent + overridden methods.
- Replace type-checking `if/else` chains with an overridden method.

## When NOT to use it / alternatives
- **Prefer composition** when you just want to reuse code, or the relationship is has-a or "behaves-like-sometimes".
  Inheritance couples the subclass to every detail of the parent.
- When types share a *capability* but no code → interface ([interfaces-and-abstract-classes](interfaces-and-abstract-classes.md)).
- Deep hierarchies (more than 2–3 levels) get fragile. A change at the top ripples down.

## Common mistakes
- Missing `@Override`, then a typo (`eats()`) silently creates a new method instead of overriding.
- Overriding `equals` in a subclass without thinking through symmetry with the parent (ATA 04 FlowerGarden is exactly
  this; see [equals-and-hashcode](equals-and-hashcode.md)).
- Downcasting everywhere (`(Hunter) t`). It usually means the method you need belongs on the parent type.
- Calling overridable methods from a constructor. The subclass's fields aren't set yet.

## How it shows up in this boot camp
- [ACTIVITY] **F20**: `Hunter` and `Doctor` extend `Traveler`, and the wagon loop says "Cast to Hunter in order to call
  specific version of hunt". *Bridge B19:* that cast is the design asking for polymorphism. If `Traveler` declared
  `hunt()` (doing nothing by default) and `Hunter` overrode it, no cast would be needed.
- [ACTIVITY] **F21**: `StickyNote` extends `Note` and overrides `toString`.
- [ACTIVITY] **ATA 04 Inheritance/VisitorLogs**: `Visit` subclasses (Amazon/Zappos/Test) override visualization
  methods, created by `VisitFactory`. **ATA 04 FlowerGarden**: `equals`/`hashCode` across `Flower` → `SymbolicFlower`.
  **ATA 04 ShoppingAdvisor**: extend abstract `ShoppingAdviserWidget`; "use polymorphism in the renderer".
- [ACTIVITY] **ATA 07** unit-two project: `Employee extends User`.
- Composition vs inheritance (C73) is never argued in the repos. ATA 04 ShoppingAdvisor Phase 2 is the place to ask
  "should this be has-a?"

## Check yourself
1. `Traveler t = new Doctor(); t.eat();` — whose `eat()` runs if `Doctor` overrides it?
2. What does `@Override` buy you?
3. Wagon has a list of Travelers. Is "Wagon extends ArrayList<Traveler>" a good idea? Why?
4. How would you remove the `(Hunter)` cast from F20's loop?

<details><summary>Answers</summary>

1. `Doctor`'s. Dispatch uses the runtime type of the object, not the variable's type.
2. A compile error if the method doesn't actually override anything (wrong name or parameters).
3. No. A wagon isn't a list. It would expose `clear()`, `add(int, …)` etc. and break the wagon's capacity rules. Use
   composition: a private `List<Traveler>` field.
4. Declare `hunt()` on `Traveler` (no-op by default) and override it in `Hunter`, then call `t.hunt()` on every
   traveler.
</details>
