---
repo: ata-week-5
activity: GroupWork/ShoppingAdvisor
concepts: [C35, C36, C37, C38, C25, C10, C11, C18]
gap_types: [Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — GroupWork/ShoppingAdvisor
**Source:** ata-week-5 / GroupWork/ShoppingAdvisor · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [04](00-module.md)

## What you built
`EditorialAdviserWidget extends ShoppingAdviserWidget`, an updated PlantUML class diagram, and a renderer that accepts the
abstract widget type.

## Why it was designed this way
[ADDED] Adding a feature by *adding a class* rather than editing existing ones (open for extension, closed for modification).
The phases mirror a real change: understand (0), design (1), implement (2), integrate (3).

## What to notice
- Phase 2 tests are introspection: they check the class exists, its superclass, a member method, and a constructor
  ([test-types](../../concepts/test-types.md)). A failure there is a naming or signature issue, not logic.
- Phase 3's `methodHasCorrectParams` checks that the renderer's parameter type is the **abstract** class. That's
  polymorphism enforced by a test.
- The service clients (`EditorialServiceClient`, `AmazonsChoiceServiceClient`) are dependencies the widget receives.

## Where people get stuck
- Diagram test failures from spelling or arrow syntax in `.puml`.
- Duplicating base-class logic in the subclass instead of calling `super`.

## Flags in the source
- None beyond the README backtick.

## Connects forward
Abstract types as parameters are what make mocking (module 05) and caching decorators (modules 12, 19) possible.
