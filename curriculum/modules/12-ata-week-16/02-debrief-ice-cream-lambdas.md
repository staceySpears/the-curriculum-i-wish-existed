---
repo: ata-week-16
activity: GroupActivity/IceCream
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — GroupActivity/IceCream
**Source:** ata-week-16 / GroupActivity/IceCream · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
Three lambda refactors in the Ice Cream Parlor service: `cartons.removeIf(Carton::isEmpty)`,
`cartons.forEach(carton -> sundae.addScoop(carton.getFlavor()))`, and `map(recipes,
RecipeConverter::fromRecipeToIngredientQueue)` (using the service's own generic `map` helper).

## Why it was designed this way
[ADDED] The same three functional interfaces (`Predicate`, `Consumer`, `Function`) applied in a codebase you already know
from module 09, done as a group.

## What to notice
- Method references (`Carton::isEmpty`, `RecipeConverter::fromRecipeToIngredientQueue`) where a lambda would just
  forward its argument.
- The learner left the lambda alternative as a comment: `recipe -> new LinkedList<>(recipe.getIngredients())`.

## Where people get stuck
- Phase 3's helper `map` is the service's own method, not `Stream.map`. Read its signature.

## Flags in the source
- Redundant with module 13 IceCreamParlor Phases 1–3 (flag 11).

## Connects forward
Module 13 adds Phase 4 (`Supplier`) and designs the parlor's DynamoDB tables.
