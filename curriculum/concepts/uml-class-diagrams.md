---
repo: design-activity-package-interfaces (first, read); design-activity-package-architecting (draw); ata-week-4/5/7/16/17, unit-two (PlantUML)
activity: F22, F23; ATA 03 BigSpender, 04 ShoppingAdvisor (diagram tested), 07 project
concepts: [C11]
gap_types: [Definitional, Procedural]
status: draft
---

# UML class diagrams (and PlantUML)
**Source:** F22 `Activity-*.png` (order-system diagram), F23 blank canvas; ATA `*.puml` files · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural

## The problem it solves
Before writing ten classes, you want to see how they relate: who owns whom, who extends whom, who calls whom. Code
shows this one file at a time. A class diagram shows the whole shape on one page, so a design can be discussed and
fixed while changes are still cheap.

## Definition
A **UML class diagram** draws each class as a box with three compartments: **name**, **fields** (`name: Type`), and
**methods** (`name(params): ReturnType`). Visibility prefixes: `+` public, `-` private, `#` protected, `~` package.
*Italic* or `<<interface>>` / `<<abstract>>` marks those kinds.

**Relationships (arrows):**

| Arrow | Name | Meaning | Code |
|---|---|---|---|
| solid line, hollow triangle ▷ | generalization | is-a (extends) | `class B extends A` |
| dashed line, hollow triangle | realization | implements | `class B implements I` |
| solid line, filled diamond ◆ | composition | owns; part dies with whole | field created and held by the whole |
| solid line, hollow diamond ◇ | aggregation | has; part can exist alone | field referencing shared objects |
| solid line | association | knows about | field |
| dashed line, open arrow ⇢ | dependency | uses temporarily | parameter / local variable |

**PlantUML** is a text format that renders to these diagrams, so a diagram can live in Git next to the code:
```
@startuml
interface Payment { +confirmPayment(total: double) }
class CardPayment implements Payment
class Order { -items: List<MenuItem> }
Order o-- MenuItem
@enduml
```

## Mental model
A class diagram is a **floor plan, not a photo**. It leaves out loops, `if`s, and method bodies and shows only rooms
(classes) and doors (relationships). If you're drawing logic, you need a different diagram (sequence or activity).

## Minimal example
A library: a `Library` **composes** `Shelf`s (shelves don't exist without the library), a `Shelf` **aggregates**
`Book`s (books can move between shelves), `EBook` **extends** `Book`, and `Book` **implements** `Comparable<Book>`.
```
@startuml
class Library { -name: String  +addShelf(): Shelf }
class Shelf { -label: String  +add(b: Book) }
class Book { -title: String  +compareTo(o: Book): int }
class EBook { -fileSizeMb: double }
interface "Comparable<Book>" as Cmp
Library *-- "many" Shelf
Shelf o-- "many" Book
EBook --|> Book
Book ..|> Cmp
@enduml
```

## When to use it
- Before implementing several interacting classes, and when explaining a design to teammates.
- To check your code against a spec (F22 gives you the diagram; ATA 04 tests check that you updated one).

## When NOT to use it / alternatives
- Don't diagram every getter in a big system. Show the classes and relationships that matter for the decision.
- Behavior over time (who calls whom, in what order) → a **sequence diagram**.
- Diagrams go stale. Prefer text formats (PlantUML) in the repo over images, so they're updated in the same commit as
  the code.

## Common mistakes
- Confusing composition (◆) with aggregation (◇). Ask: "if the whole is deleted, do the parts go too?"
- Arrowheads on the wrong end. The triangle points **to the parent/interface**.
- Marking interface methods private (`-`). [ACTIVITY] F22's diagram does this for `Payment` (flag 21).
- Drawing implementation detail (every loop variable) instead of structure.

## How it shows up in this boot camp
- [ACTIVITY] **F22**'s diagram: `Order System` composes `Menu` (filled diamond), `Menu` and `Order` aggregate
  `MenuItem` (hollow diamonds), `Order System` has a dashed dependency on `Payment`, and `Customer` is associated with
  `Order System`. You implement it as the interfaces and abstract classes listed in `OrderSystem.java`.
- [ACTIVITY] **F23**'s image is a blank canvas: "Create your UML class diagram here", with only `DealerService.deal(int):
  CardSetDTO` given. You design first, then code.
- [ACTIVITY] **ATA 03 BigSpender** provides a class diagram. **ATA 04 ShoppingAdvisor** has you update a PlantUML diagram
  and tests check it. `.puml` files also appear in ATA weeks 7, 16, 17 and the unit-two project. *Bridge B15:* the same
  notation, now written as text.

## Check yourself
1. Draw (in words) the arrow for "`Doctor` extends `Traveler`".
2. A `Wagon` holds `Traveler`s who can leave and join other wagons. Composition or aggregation?
3. In F22's diagram `MenuItem`'s fields are `-`. What does that tell you to write in code?
4. Why keep diagrams as PlantUML text rather than PNGs?

<details><summary>Answers</summary>

1. A solid line from `Doctor` to `Traveler` with a hollow triangle at `Traveler`.
2. Aggregation (◇): travelers exist independently of any one wagon.
3. `private` fields, accessed through public methods such as `getPrice()`/`setPrice()`.
4. Text diffs in code review, lives next to the code, can be updated in the same commit, and tools or tests can read it.
</details>
