---
repo: ata-week-5
activity: Inheritance/VisitorLogs
concepts: [C35, C36, C37, C38, C25, C10, C11, C18]
gap_types: [Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Inheritance/VisitorLogs
**Source:** ata-week-5 / Inheritance/VisitorLogs · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [04](00-module.md)

## What you built
`AmazonAccountVisit`, `ZapposAccountVisit`, and `TestVisit` overriding the base `Visit` visualization, returned by `VisitFactory`.

## Why it was designed this way
[ADDED] The visualizer calls one method on every visit and gets different colors, with no `if (visit is Amazon)` chain.
That's polymorphism in its plainest form, plus a simple factory.

## What to notice
- The tests name the requirement: `visit_type_amazon_overrides_methods_and_exists_extends_Visit`.
- `VisitColor` holds ANSI escape codes; output looks right only in a terminal that supports them.
- The factory hides which subclass is created.

## Where people get stuck
- Two TODOs both say "Return an Amazon account visit". Read the method names to see which is which.
- ANSI codes printing as garbage in some IDE consoles.

## Flags in the source
- Duplicate TODO text in `VisitFactory` (minor).

## Connects forward
Factories reappear as Dagger `@Provides` methods (P3) and Spring `@Bean` methods (module 13+).
