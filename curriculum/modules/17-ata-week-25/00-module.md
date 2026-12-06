---
repo: ata-week-25
activity: Streams/FileValidator, Streams/ListProcessing, Streams/Drills, Optionals/ProductInventory, Optionals/Publisher, Groupwork (ProductPage)
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# 17 — Streams and Optionals

**Source repo:** `ata-week-25` · **Kind:** activities (5) + group work · **Prerequisites:** 16

## Why this module exists
[ADDED] Streams replace hand-written loops with a pipeline (source → transformations → result). Optional replaces 'might be null' with a type that forces callers to handle absence. Both make intent explicit. Both are easy to overuse, which the code-golf group work makes you weigh.

## Read first (pre-lessons)
- [streams](../../concepts/streams.md) — source → intermediate → terminal, laziness, `map`/`filter`/`sorted`/`collect`, `Collectors`
- [optional-and-null](../../concepts/optional-and-null.md) — the Optional section: `ofNullable`, `map`, `flatMap`, `orElse`, `ifPresent`, and when *not* to use it

## Revisit
- [functional-interfaces-and-lambdas](../../concepts/functional-interfaces-and-lambdas.md) — every stream stage takes one
- [maps-and-sets](../../concepts/maps-and-sets.md) — `groupingBy` produces maps; `toSet` dedupes
- [comparable-and-comparator](../../concepts/comparable-and-comparator.md) — `sorted(Comparator.comparing(...))`

## The activity
[ACTIVITY]
- **Streams/FileValidator**: the loop version `validateFiles()` is given; implement `validateFilesStream()` stage by stage: `createStream`, `makeLowerCaseStream`, `removeDraftFilesStream` ("Filters out all files in a stream with \"draft\" in their name"), `removeHiddenFilesStream` ("files that start with a period"), `sortListStream`, `collectStreamResults`.
- **Streams/ListProcessing**: `FileProcessor.filterDocs` ("only the file names for .txt or .md files, all lowercase and sorted alphabetically"), `filterJava` (".java files, with each file capitalized", as a `Set`), `sortAndSubmitAll` ("submits them in order to the project server via… `submitToProject()`").
- **Streams/Drills**: `ConvertToStreamsDrills` ("Convert the following methods from using for loops to using Streams"), `StreamDrills`, `CollectingDrills` ("You may need to explore the Collectors javadoc"), `OptionalDrills`, `TransactionQuestions` ("Use the provided Trader and Transaction data… Do NOT modify the Trader or Transaction data").
- **Optionals/ProductInventory**: `findProductNames()` and `isProductReady(productID)` with validation done in the methods ("WARNING: DO NOT EDIT THE CONSTRUCTOR… we're specifically asking for validation for these in the methods").
- **Optionals/Publisher**: "Finds the publisher of the latest paperback version of the named author's highest-rated book". Phase 0 is a null-check version (`nullchecks/`); then rewrite it in `optionals/` where each step returns `Optional`.
- **Groupwork (ProductPage)**: code golf on product-page helpers. Each method's Javadoc gives a "Golf score" for the provided code, a "Par", and a blank "Your score:". `getFirstBuyingOption` (score 10, par 4), `extractMainImageUrl` (18, 8), a LOOK-variant image method (24, 11), a product query (22, 24).

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew streams-filevalidator-test` per the repo README. Also `streams-listprocessing-test`, `optionals-productinventory-test`, `optionals-publisher-phase0-test` … `-phase2-test`, `streams-drills-collectingdrills-test`, `-converttostreamsdrills-test`, `-optionaldrills-test`, `-streamdrills-test`, `-transactionquestions-test`, `groupwork-productpage-test`. No AWS. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Read a pipeline as a sentence: *from* the files, *keep* the ones that…, *turn each into*…, *sort*, *collect into a list*. If you can't say it, the pipeline is doing too much. Streams are lazy: nothing runs until the terminal operation, and a stream can be consumed only once. For Optional, return it from methods whose result may be absent. Don't use it for fields or parameters, and don't call `.get()` without a check. `opt.map(...).orElse(...)` is the idiomatic chain.

## Flags in the source
- `FileProcessor.filterDocs` filters with `!file.contains(".txt, .md")`, which tests for that literal string, so every file passes. It should keep names ending in `.txt` or `.md` (flag 47).
- `ProductInventory.findProductNames()` is commented out, but `ProductInventoryTest` calls it, so the test source doesn't compile. `isProductReady` discards `Optional.ofNullable(productID).orElseThrow(...)`'s value. Using Optional as a null-check is a known anti-pattern (flag 47).
- Checked-in stubs remain: `StreamDrills` (10), `TransactionQuestions` (7), `OptionalDrills`, `CollectingDrills`, and the `optionals/` Publisher (`// Your code goes here`) (flag 47).
- Groupwork: Amazon-internal URLs (`api.corp.amazon.com`, `drive-render.corp.amazon.com`), `@author` tags, and "Your score:" left blank (flag 9). How the golf score is counted isn't stated in the repo.

## After you finish
- [Streams/FileValidator](02-debrief-file-validator.md)
- [Streams/ListProcessing](02-debrief-list-processing.md)
- [Streams/Drills](02-debrief-stream-drills.md)
- [Optionals/ProductInventory](02-debrief-product-inventory.md)
- [Optionals/Publisher](02-debrief-publisher.md)
- [Groupwork (ProductPage)](02-debrief-product-page.md)
