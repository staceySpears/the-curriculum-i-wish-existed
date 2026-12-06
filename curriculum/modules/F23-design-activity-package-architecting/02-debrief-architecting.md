---
repo: design-activity-package-architecting
activity: Game, Main
concepts: [C35, C11]
gap_types: [Procedural, Tradeoff]
status: draft
---

# Debrief — Game, Main
**Source:** design-activity-package-architecting / Game, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F23](00-module.md)

## What you built
Your own class diagram plus abstract `Player`, `CardHand`, `Card`, `Game` and a concrete `Poker` game that asks
`DealerService` for cards.

## Why it was designed this way
[ADDED] F22 gave you the design. F23 gives you only requirements, so the design is your work. That's the real job: turn
prose into structure, then structure into code.

## What to notice
- `Game.requestDeal` returns a **DTO** from a service, the same boundary pattern as F26/F27 ([dtos-and-models](../../concepts/dtos-and-models.md)).
- `checkHand` is the natural abstract method: each game judges hands differently.
- Data-only classes (`Card`) gain nothing from being abstract.

## Where people get stuck
- Starting to code with no diagram, then rewriting relationships mid-way.
- Arrays vs lists for `cardArray` (the spec says array).

## Flags in the source
- "Everything abstract" requirement.

## Connects forward
ATA 04 ShoppingAdvisor has you update a PlantUML diagram that tests check. ATA project modules start from architecture
diagrams.
