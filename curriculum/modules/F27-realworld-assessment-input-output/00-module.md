---
repo: realworld-assessment-input-output
activity: FruitDTO, FruitHttpClient, Main
concepts: [C114, C56, C69, C113]
gap_types: [Procedural, Debugging]
status: draft
---

# F27 — Input/Output (assessment): Fruit API

**Source repo:** `realworld-assessment-input-output` · **Kind:** assessment · **Prerequisites:** F26

## Why this module exists
[ADDED] The full round trip: GET a list into typed DTOs, then serialize a DTO to JSON and PUT it.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [http-and-json](../../concepts/http-and-json.md) — TypeReference for lists; writeValueAsString; PUT
- [dtos-and-models](../../concepts/dtos-and-models.md) — nested DTOs (Nutritions)

## The activity
[ACTIVITY] `FruitDTO.java`: "TODO: use DTO Generator to fill in getters and setters for FruitDTO and Nutritions … make sure to remove 'abstract' from the FruitDTO class definition".
`FruitHttpClient.java`: "look through the documentation to determine the correct URL" (all / carbohydrates 0–5 / calories 100–1000), "TODO: create a URL object", "TODO: make the GET request and return the list of FruitDTOs", "TODO: create a sample FruitDTO object based on what you want to send in your PUT request", "TODO: convert FruitDTO to JSON using the Jackson library", "TODO: make a PUT request with the data, and return the response".
`Main.java`: "do not change code in main()". Tests: `getDesiredURLTest_All/LowCarb/HighCal`, `getFruitsTest`, `getFruitsListTest`, `putFruitTest`, `gettersAndSettersTest`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist. **If the external API is down:** the repo has saved responses (`all_fruits.json`). Point a temporary method at the file (`Files.readString`) so you can practise the JSON-mapping half on its own.

## Module notes
[ADDED] "Look through the documentation" is a real skill: find the endpoint and query format in the API's docs instead of guessing. The PUT accepts 201 or 202 in your solution. Ask why a server might return Accepted (202, "queued") rather than Created (201).

## Flags in the source
- README is title-only ("# Kenzie Java Project").
- fruityvice.com availability not guaranteed.

## After you finish
- [FruitDTO, FruitHttpClient, Main](02-debrief-fruit-api.md)
