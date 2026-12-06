---
repo: ata-week-8
activity: Statics/ShippingBoxes
concepts: [C10, C33, C40, C43, C44, C45, C61]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — Statics/ShippingBoxes
**Source:** ata-week-8 / Statics/ShippingBoxes · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [06](00-module.md)

## What you built
`TrackedBox`, whose tracking id combines its box id with a random UUID.

## Why it was designed this way
[ADDED] It introduces globally unique ids without a central counter ([dates-and-ids](../../concepts/dates-and-ids.md)).

## What to notice
- You can't assert a random value, so the test checks length and prefix: "we're unit testing based on the expected length of
  the key".
- `UUID.randomUUID().toString()` is always 36 characters.

## Where people get stuck
- Generating the UUID in the getter (a new id on every call) instead of once at construction.

## Flags in the source
- None found.

## Connects forward
P2 keys users, roles, and departments by `UUID`; later DynamoDB tables use generated ids as partition keys.
