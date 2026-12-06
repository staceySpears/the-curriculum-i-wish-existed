---
repo: ata-week-16
activity: LambdaExpressions/PriceManager
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — LambdaExpressions/PriceManager
**Source:** ata-week-16 / LambdaExpressions/PriceManager · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`PriceCalculator.calculateTotalPrices(prices, priceComputer)` applies a `Function<BigDecimal, BigDecimal>` to each price.
`PriceManager` should pass a different lambda for each state's tax/fee rule.

## Why it was designed this way
[ADDED] Strategy-by-lambda: the *loop* is written once, and the *rule* varies. Three states means three lambdas, not three
loops.

## What to notice
- Intended shape: `calculator.calculateTotalPrices(prices, p -> p.add(setupFee).multiply(salesTax))`.
- `BigDecimal` is immutable. `price.multiply(x)` returns a new value; you must use the return value. That's exactly the bug
  in the checked-in `PriceCalculator` (see flags).
- Lambdas can capture `salesTax`/`setupFee` because they're effectively final parameters.

## Where people get stuck
- Ignoring `apply`'s return value.
- Solving it without lambdas (passes some tests, misses the point).

## Flags in the source
- Checked-in `PriceCalculator` discards `priceComputer.apply(price)` and adds the original price. `PriceManager` uses loops
  instead of the calculator, and its TODOs remain (flag 41).

## Connects forward
`Function` composition (`andThen`) and `stream().map(...)` in module 17.
