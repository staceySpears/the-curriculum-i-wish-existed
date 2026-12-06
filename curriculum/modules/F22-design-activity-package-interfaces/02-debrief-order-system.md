---
repo: design-activity-package-interfaces
activity: OrderSystem, Main
concepts: [C34, C35, C11]
gap_types: [Definitional, Contextual, Tradeoff]
status: draft
---

# Debrief — OrderSystem, Main
**Source:** design-activity-package-interfaces / OrderSystem, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F22](00-module.md)

## What you built
Two interfaces (`Customer`, `Payment`), four abstract classes (`OrderSystem`, `Order`, `Menu`, `MenuItem`), and concrete
implementations the tests can instantiate (e.g. a card payment).

## Why it was designed this way
[ADDED] The design separates *capabilities* (pay, act as a customer) from *families with shared state* (orders, menus).
Tests only create objects, so the activity checks structure, not behavior.

## What to notice
- An abstract class can't be instantiated, so tests need concrete subclasses.
- Interfaces let `OrderSystem.makePayment` accept any payment kind.
- The diagram's arrows become fields (composition/aggregation) or parameters (dependency).

## Where people get stuck
- Making interface methods private because the diagram says `-` (compile error).
- Trying to `new Menu()` when `Menu` is abstract.

## Flags in the source
- Private methods on an interface in the diagram.

## Connects forward
F23 asks you to draw the diagram yourself. ATA 05 (`BankAccount`, `CookieInspector`) and ATA 19/20 (DAO interfaces) use
interfaces as test and caching seams.
