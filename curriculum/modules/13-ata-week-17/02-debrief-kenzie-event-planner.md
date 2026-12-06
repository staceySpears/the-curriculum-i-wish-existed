---
repo: ata-week-17
activity: GroupWork/KenzieEventPlanner
concepts: [C68, C67, C69, C82, C83, C79, C77, C78, C49]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — GroupWork/KenzieEventPlanner
**Source:** ata-week-17 / GroupWork/KenzieEventPlanner · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [13](00-module.md)

## What you built
In an existing events/members/invites service: a GSI design for `GetEventsForOrganizer` (`gsiDesign.txt`), the GSI in
`events_table.yaml`, and an `EventDao` query on `EVENTS_BY_ORGANIZER_INDEX` with
`"organizerId = :organizerId"` and `withConsistentRead(false)`. Later phases cover the remaining README steps.

## Why it was designed this way
[ADDED] The worksheet walks through the exact reasoning a design review expects: which table holds the data, why the base
table's keys can't answer it, the GSI partition key, the sort key, and the projection.

## What to notice
- The team's answers: partition key `organizerId`, sort key `time`, projection ALL. The worksheet itself spells out the
  trade-off: INCLUDE saves space, ALL avoids a second read when the operation returns the whole event.
- `DeleteMemberActivity`: "Handles a request to delete a member. Actually deletes the member from datastore for privacy
  reasons." Cancelling an event, by contrast, keeps the data (there's a model that "Represents an invite to a canceled
  event. Unmodifiable."). Deletion policy is a design decision too.
- The README is long and written for an Amazon-internal toolchain. Translate as you go: "RDE workflow" → `./gradlew` task,
  "ada credentials" → `aws configure`.

## Where people get stuck
- Querying the GSI before the CloudFormation update has finished backfilling it.

## Flags in the source
- Amazon-internal references (flag 6). Duplicate Javadoc on three handlers; committed `bin/`; answered worksheet
  (flag 35).

## Connects forward
P4 and the team projects (modules 15–21) all repeat "list access patterns → design keys/GSIs → write DAO".
