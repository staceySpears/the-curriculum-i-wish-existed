---
repo: realworld-activity-input-http
activity: ActivityDTO, Main
concepts: [C114, C56, C69, C111]
gap_types: [Definitional, Contextual, Debugging]
status: draft
---

# F26 — Making HTTP Requests using Serialization

**Source repo:** `realworld-activity-input-http` · **Kind:** activity · **Prerequisites:** F25

## Why this module exists
[ADDED] Your first client for a real web API: build a URL, send a GET, check the status, map JSON into a DTO, and format the result.

## Read first (pre-lessons)
- [http-and-json](../../concepts/http-and-json.md) — URL/query string, GET, status codes, HttpClient, Jackson readValue
- [dtos-and-models](../../concepts/dtos-and-models.md) — what a DTO is for

## Revisit
- [methods](../../concepts/methods.md) — overloaded formatURL
- [strings](../../concepts/strings.md) — String.format for output

## The activity
[ACTIVITY] `Main.java`: "Initialize the required constant variable here" (base URL `…boredapi.com/api/activity`).
- `formatURL`: "Formats URL query string with one property" and "Overload method: Formats URL query string with two properties"
- `getURLResponse`, `getActivityRandom`, `getActivityTypeForGroup`, `formatActivityOutput`: "TODO: Fill out method and update return value"
- "read json file data to String", "parse JSON string into formatted output", "Test for error checking: this last one does not have a return. Should print 'No activity found'".
`ActivityDTO`: activity, type, participants, price, link, key, accessibility. Tests: `canFormatURL_OnePropertyAndValue`, `…TwoPropertiesAndValues`, `canGetURLResponse`, `canMapActivity`, `canGetActivityTypeForGroup`, `canFormatActivityOutput`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist. **If the external API is down:** the repo has saved responses (`input.txt`, `demo.txt`). Point a temporary method at the file (`Files.readString`) so you can practise the JSON-mapping half on its own.

## Module notes
[ADDED] Split the work into four testable steps (URL → response string → DTO → formatted string), which is how the tests are organized. The "No activity found" case is the API's way of signalling an empty result. Handle it explicitly before mapping.

## Flags in the source
- boredapi.com may no longer be available (inventory flag 24).

## After you finish
- [ActivityDTO, Main](02-debrief-input-http.md)
