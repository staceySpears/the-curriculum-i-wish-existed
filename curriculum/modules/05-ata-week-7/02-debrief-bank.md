---
repo: ata-week-7
activity: HandlingExceptions/Bank
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — HandlingExceptions/Bank
**Source:** ata-week-7 / HandlingExceptions/Bank · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [05](00-module.md)

## What you built
`CheckingAccount.deposit/withdraw/getBalance` on `BigDecimal` amounts, `Validator.validate`, and `Bank.transfer`.

## Why it was designed this way
[ADDED] The hierarchy encodes a policy ([exceptions](../../concepts/exceptions.md)):
`InsufficientFundsException extends TransactionException extends Exception` is **checked**, because running out of money is an
expected business outcome callers must handle. `InvalidInputException extends RuntimeException` is **unchecked**, because a
null or negative amount is a caller bug.

## What to notice
- `withdraw(...) throws InsufficientFundsException` appears in the signature; `deposit` and `validate` declare nothing, because
  their failure is unchecked.
- `transfer_insufficientFunds_returnsFalse` vs `transfer_nullInput_InvalidInputExceptionThrown`: `transfer` *handles* the
  checked exception (returns `false`) and *lets the unchecked one through*.
- Compare `BigDecimal` with `compareTo`, not `equals` (`equals` also compares scale: `1.0` ≠ `1.00`).

## Where people get stuck
- Catching `Exception` broadly and hiding `InvalidInputException`.
- Withdrawing before validating, which leaves a half-done transfer if the deposit then fails.

## Flags in the source
- None in the starter. Note on the checked-in solution: `transfer` catches `InvalidInputException` and throws a *new* one
  ("Input Not Valid"), discarding the original message and cause. Letting it propagate (or passing `e` as the cause) is
  better. Left unchanged.

## Connects forward
Exception-to-status-code mapping in Lambda handlers (P3 `CreateExpense`: `InvalidDataException` → 400) is the same decision
one layer up.
