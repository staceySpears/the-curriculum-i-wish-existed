---
repo: ata-week-8 (Statics/ShippingBoxes UUID); ata-week-14 (DynamoDBScan/IceCream ZonedDateTimeConverter); ata-week-16 (KenzieGaming); ata-week-17; P5
activity: 06 ShippingBoxes; 09 IceCream; 12 KenzieGaming; 13 *; P5
concepts: [C57, C61]
gap_types: [Definitional, Assumed prerequisite, Debugging]
status: draft
---

# Dates, times, and unique IDs (`java.time`, `UUID`)
**Source:** ATA 06 ShippingBoxes (`trackingId = boxId + UUID.randomUUID().toString()`); ATA 09 IceCream `ZonedDateTimeConverter` · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite, Debugging

> **Gap note:** neither topic is introduced by any activity (C57, C61 are "—" in the *introduced* column). Both show up
> already written in the starter code.

## The problem it solves
- **Time:** "3pm" doesn't mean much without a date and a time zone. Storing times as raw strings or `long`s leads to
  off-by-hours bugs, especially across servers in different zones or across daylight-saving changes.
- **IDs:** a distributed system can't ask one central counter for "the next id" on every insert. It needs ids that any
  machine can generate on its own **without collisions**.

## Definition
- **`java.time`** (Java 8+): immutable and thread-safe, replacing the old `Date`/`Calendar`.
  - `Instant`: a point on the UTC timeline (machine time).
  - `LocalDate`/`LocalDateTime`: a calendar date/time **with no zone** ("my birthday").
  - `ZonedDateTime`: date + time + zone, an unambiguous human time.
  - `Duration` (seconds/nanos) and `Period` (days/months).
  - `DateTimeFormatter.ISO_DATE_TIME` formats and parses the ISO-8601 string `2024-03-10T14:30:00-05:00[America/Chicago]`.
- **`UUID`**: a 128-bit identifier. `UUID.randomUUID()` produces a random (version 4) one, written as 36 characters
  (`3f2b…-…`). The odds of a collision are negligible.
- **Converter:** a database like DynamoDB stores strings and numbers, not Java objects. A `DynamoDBTypeConverter<String,
  ZonedDateTime>` translates in both directions.

## Mental model
`Instant` is **what the atomic clock says**. `ZonedDateTime` is **what the wall clock says in a particular city**.
A UUID is a **lottery ticket number so long that two people never draw the same one**.

## Minimal example
```java
ZonedDateTime placed = ZonedDateTime.now(ZoneId.of("America/New_York"));
ZonedDateTime due    = placed.plusDays(3);
String stored        = placed.format(DateTimeFormatter.ISO_DATE_TIME);   // to DB
ZonedDateTime back   = ZonedDateTime.parse(stored);                      // from DB
boolean late         = ZonedDateTime.now().isAfter(due);
long hours           = Duration.between(placed, due).toHours();          // 72

String orderId = UUID.randomUUID().toString();     // e.g. "9b1d1e3c-7f0a-4c55-9d3e-2f7f9a1c2b10"
```
Sortable storage tip: ISO-8601 strings in the **same zone/offset** sort chronologically as strings, which matters for
DynamoDB sort keys.

## When to use it
- `Instant` or `ZonedDateTime` for timestamps you store or compare; `LocalDate` for date-only facts.
- `UUID` for primary keys created by the application (orders, users, events).

## When NOT to use it / alternatives
- Don't use `Date`, `Calendar`, or `SimpleDateFormat` in new code (they're mutable and not thread-safe).
- Don't use UUIDs for human-facing codes (too long to read aloud). Use a short code with a uniqueness check.
- Don't call `ZonedDateTime.now()` deep inside logic you want to test. Pass in a `Clock` or the time so tests are
  deterministic.

## Common mistakes
- Comparing `ZonedDateTime`s with `equals`, which also compares the zone. Use `isEqual`/`isBefore`/`isAfter` to compare
  instants.
- Storing `LocalDateTime` (no zone) for events that happen across zones.
- Asserting on a generated UUID's exact value in a test. Assert on its format or length, or inject the generator.
  ShippingBoxes' test says it: "Since the trackingId is randomly generated we're unit testing based on the expected length of the key".
- Mixing offsets in string sort keys, which then sort wrong.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 06 Statics/ShippingBoxes**: `TrackedBox` builds `trackingId = boxId + UUID.randomUUID().toString()`;
  the test is `getTrackingId_fromTrackedBox_returnsBoxIdAndUUID`.
- [ACTIVITY] **ATA 09 DynamoDBScan/IceCream**: `ZonedDateTimeConverter implements DynamoDBTypeConverter<String,
  ZonedDateTime>` ("Converts ZonedDateTime objects to Strings, and Strings representing ZonedDateTimes into ZonedDateTime
  objects"), used on `Receipt` and in scan filters by date range.
- [ACTIVITY] **ATA 12 KenzieGaming**, **ATA 13**, and **P5** reuse the same converter pattern. P2's IAM models are keyed by
  `UUID` (`new User(UUID.randomUUID(), …)`).

## Check yourself
1. What's the difference between `LocalDateTime` and `ZonedDateTime`?
2. Why can't DynamoDBMapper store a `ZonedDateTime` without help?
3. Why are UUIDs useful in a system with many servers?
4. How do you test code that calls `UUID.randomUUID()` or `now()`?

<details><summary>Answers</summary>

1. `ZonedDateTime` includes a time zone, so it names an exact instant. `LocalDateTime` doesn't.
2. DynamoDB only stores primitives like strings and numbers. A converter turns the object into a string and back.
3. Each server can generate ids on its own with negligible collision risk. No central counter is needed.
4. Assert on structure rather than exact value, or inject a `Clock` or id supplier you control in the test.
</details>
