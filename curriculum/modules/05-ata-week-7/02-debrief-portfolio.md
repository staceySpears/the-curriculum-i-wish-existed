---
repo: ata-week-7
activity: Mocks/Portfolio
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Mocks/Portfolio
**Source:** ata-week-7 / Mocks/Portfolio · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [05](00-module.md)

## What you built
`Portfolio` (a well-encapsulated stock → quantity map) and tests for `PortfolioManager` with a mocked `StockExchangeClient`.

## Why it was designed this way
[ADDED] The stock exchange is a remote dependency with changing prices, so it can't be tested for real. Mocking it lets
you script prices and assert buy and sell results ([mocking](../../concepts/mocking.md)).

## What to notice
- `getStocks_modifyingMapPassedToConstructor_doesntChangeInternalRepresentation` and
  `getStocks_portfolioIsWellEncapsulated_returnsCopyOfStocks`: copy in, copy out ([maps-and-sets](../../concepts/maps-and-sets.md)).
- `removeStocks_exactlyEnoughStockInPortfolio_removesFromMap`: quantity 0 means the key is gone.
- `buy_nonExistingStock_returnsNull` and `sell_notEnoughStocksToSell_returnZeroValue` are two different failure signals.
  Note the inconsistency ([optional-and-null](../../concepts/optional-and-null.md)).

## Where people get stuck
- Storing the constructor's map directly.
- Stubbing `getPrice` with a different argument than the code passes.

## Flags in the source
- None found.

## Connects forward
Client wrappers around remote services (C72) return in RackMonitor and P5.
