---
repo: design-activity-package-interfaces
activity: OrderSystem, Main
concepts: [C34, C35, C11]
gap_types: [Definitional, Contextual, Tradeoff]
status: draft
---

# F22 — Designing Interfaces

**Source repo:** `design-activity-package-interfaces` · **Kind:** activity · **Prerequisites:** F21

## Why this module exists
[ADDED] Turning a provided design (a UML diagram) into interfaces and abstract classes. It's the first time you code against contracts instead of concrete classes.

## Read first (pre-lessons)
- [interfaces-and-abstract-classes](../../concepts/interfaces-and-abstract-classes.md) — contract vs partial implementation, and when to choose which
- [uml-class-diagrams](../../concepts/uml-class-diagrams.md) — how to read the provided diagram's boxes and arrows

## Revisit
- [inheritance-and-polymorphism](../../concepts/inheritance-and-polymorphism.md) — concrete subclasses extend the abstract ones

## The activity
[ACTIVITY] README: "Java - Designing Interfaces - Activity". `OrderSystem.java`: "Define your objects here. Interfaces: Customer, Payment. Abstract Classes: OrderSystem, Order, Menu, MenuItem". `Main.java`: "implement Payment", "implement Customer".
Diagram `Activity-ede07….png`: `Customer` (`createProfile`, `updateProfile`, `login`); `Order System` (`menuList`, `paymentOption`, `currentOrder`, `currentCustomer`; `selectMenu`, `makePayment`) composes `Menu`; `Order` (`items`, `total`, `status`; `addItem`, `removeItem`, `getTotal`) aggregates `MenuItem` (private `itemID`, `name`, `price`, `availability`); `Payment` (`confirmPayment`, `printReceipt`) is a dashed dependency.
Tests: `canCreateCardPayment`, `canCreateCustomer`, `canCreateOrderSystem`, `canCreateMenu`, `canCreateMenuItem`, `canCreateOrder`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Map each box to code before typing: interface → `interface`, abstract → `abstract class`, `+` → public, `-` → private, filled diamond → a field the owner creates, hollow diamond → a field holding shared objects. Then ask the design question the repo skips: why is `Payment` an interface but `Order` an abstract class? (Many payment kinds share no code; orders share state.)

## Flags in the source
- Diagram marks `Payment` methods private (`-`), but interface methods are public (inventory flag 21).

## After you finish
- [OrderSystem, Main](02-debrief-order-system.md)
