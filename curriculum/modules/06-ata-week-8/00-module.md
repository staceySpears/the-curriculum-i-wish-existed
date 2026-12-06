---
repo: ata-week-8
activity: Statics/Fulfillment, Statics/Restaurant, Statics/ShippingBoxes, GroupActivity/AmazonScout
concepts: [C10, C33, C40, C43, C44, C45, C61]
gap_types: [Contextual, Tradeoff]
status: draft
---

# 06 — Statics, constants, and enums

**Source repo:** `ata-week-8` · **Kind:** activities (3) + group activity · **Prerequisites:** 05

## Why this module exists
[ADDED] When behavior belongs to the class rather than an object: static validators, utility classes, class-level id generation, and enums that know their own opposite.

## Read first (pre-lessons)
- [dates-and-ids](../../concepts/dates-and-ids.md) — `UUID.randomUUID()` in ShippingBoxes

**Module-local lessons:**
- [Utility classes](01-pre-utility-classes.md) — Restaurant builds a non-instantiable `StringValidator`

## Revisit
- [static-and-constants](../../concepts/static-and-constants.md) — every activity here
- [exceptions](../../concepts/exceptions.md) — custom `DimensionValueException`, `InvalidStringException`
- [enums](../../concepts/enums.md) — `NavigationStep` holds its own reverse mapping
- [test-types](../../concepts/test-types.md) — Fulfillment introspects the `static`/`public` modifiers

## The activity
[ACTIVITY]
- **Statics/Fulfillment**: `Box` "Constructs a Box object if the dimensions are valid", throwing `DimensionValueException` ("tells if the dimension length is too great"). Tests: `boxClass_inspectMethods_validateBoxDimensionsStatic`, `…Public`.
- **Statics/Restaurant**: `StringValidator`: "Create a private constructor so StringValidator objects cannot be created."; `containsForbiddenWord`, `greaterThanMaxLength` throw `InvalidStringException`.
- **Statics/ShippingBoxes**: `TrackedBox` builds its tracking id once, in the constructor: `boxId + UUID.randomUUID().toString()`. Test comment: "Since the trackingId is randomly generated we're unit testing based on the expected length of the key".
- **GroupActivity/AmazonScout**: `NavigationStep` "can be reversed to get the corresponding step for a return route"; `RoundTripGenerator` "Computes a round trip route… given the first half of the trip". 

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew statics-fulfillment-test` per the repo README. Also `statics-restaurant-test`, `statics-shippingboxes-test`, `groupactivity-amazonscout-test`. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] `static` means one per class, not one per object. That's right for stateless validation and constants, and wrong for anything you'll want to mock or vary per instance. AmazonScout keeps the reversal rule *inside the enum*: a `private static final Map<NavigationStep, NavigationStep>` lookup behind `NavigationStep.reverseNavigationStep(step)`, plus a static `turnAround()`. That's static data and static behavior on an enum, the module's theme.

## Flags in the source
- None found in this repo.

## After you finish
- [Statics/Fulfillment](02-debrief-fulfillment.md)
- [Statics/Restaurant](02-debrief-restaurant.md)
- [Statics/ShippingBoxes](02-debrief-shipping-boxes.md)
- [GroupActivity/AmazonScout](02-debrief-amazon-scout.md)
