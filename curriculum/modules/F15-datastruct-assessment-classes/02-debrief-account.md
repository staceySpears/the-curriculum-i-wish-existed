---
repo: datastruct-assessment-classes
activity: Account, Main
concepts: [C19, C20, C43, C111]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — Account, Main
**Source:** datastruct-assessment-classes / Account, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F15](00-module.md)

## What you built
An `Account` with private state, three constructors, guarded withdrawals, and an all-or-nothing transfer.

## Why it was designed this way
[ADDED] The withdrawal rule lives *inside* `Account`, so no caller can break it. The transfer tests whether you use that
rule (call `makeWithdrawal` and check its result) or work around it by poking at balances.

## What to notice
- Returning `0` for a failed withdrawal is a sentinel ([input-validation](../../concepts/input-validation.md)). It works,
  but a caller can forget to check. ATA 05 Bank uses a checked exception instead, so the compiler won't let them forget.
- Overloaded constructors should delegate (`this(name, generateId(), 0)`) instead of duplicating code.
- Money as `double` is accepted here. Real systems use `BigDecimal` ([variables-and-types](../../concepts/variables-and-types.md)).

## Where people get stuck
- Depositing before confirming the withdrawal succeeded.
- Message text not matching exactly ("1000.0" vs "1000").

## Flags in the source
- README typo.

## Connects forward
ATA 05 HandlingExceptions/Bank is this assessment again with custom checked exceptions and a `Validator`.
