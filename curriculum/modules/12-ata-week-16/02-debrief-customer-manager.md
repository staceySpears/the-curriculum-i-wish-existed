---
repo: ata-week-16
activity: LambdaExpressions/CustomerManager
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — LambdaExpressions/CustomerManager
**Source:** ata-week-16 / LambdaExpressions/CustomerManager · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`checkCustomers`: `getCustomers().forEach(c -> { if (!checkCustomer(c)) emailCustomer(c); })`, returning the emailed list.

## Why it was designed this way
[ADDED] `forEach` takes a `Consumer`, an action with no return value. It's the side-effecting counterpart to `map`.

## What to notice
- The checked-in lambda calls `databaseManager.checkCustomer(emailedCustomer)` once on its own (result discarded) and
  again in the `if`. Harmless here; in real code it's a duplicate database call.
- The variable name `emailedCustomers` holds *all* customers. Naming it for what it will become is a readability trap.

## Where people get stuck
- Trying to modify a local `int` counter inside the lambda: not allowed, since captured locals must be effectively final.

## Flags in the source
- Double `checkCustomer` call (flag 41).

## Connects forward
`forEach` vs `stream().filter(...).forEach(...)` in module 17.
