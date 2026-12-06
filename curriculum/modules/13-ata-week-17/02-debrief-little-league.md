---
repo: ata-week-17
activity: DynamoDBIndexDesign/LittleLeague
concepts: [C68, C67, C69, C82, C83, C79, C77, C78, C49]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — DynamoDBIndexDesign/LittleLeague
**Source:** ata-week-17 / DynamoDBIndexDesign/LittleLeague · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [13](00-module.md)

## What you built
`Match` mapping annotations (including `@DynamoDBIndexHashKey`/`@DynamoDBIndexRangeKey` for the GSIs) and three DAO methods.
Home and away matches are each a query on a GSI with
`"homeTeam = :homeTeam and matchDate between :matchDateStart and :matchDateEnd"`, and all matches is the two lists
combined.

## Why it was designed this way
[ADDED] The base table is keyed for one lookup; "matches for team X in date range" needs a different key. Two GSIs (home
team, away team), each with `matchDate` as the sort key, turn that scan into two cheap queries.

## What to notice
- `withIndexName(HOME_TEAM_MATCHES_INDEX)` + `withConsistentRead(false)`: GSIs only support eventually consistent reads.
- A key condition supports `=` on the partition key and `between`/`<`/`begins_with` on the sort key. That's why `matchDate`
  is the GSI sort key.
- `getAllMatchesForTeam` concatenates two queries; there's no OR across indexes. The result isn't sorted by date unless you
  sort it.

## Where people get stuck
- Index names must match `match_table.yaml` exactly.
- Setting `withConsistentRead(true)` on a GSI query: `ValidationException`.

## Flags in the source
- None specific; see the module-level AWS note.

## Connects forward
KenzieEventPlanner below has you *design* the GSI before you query it.
