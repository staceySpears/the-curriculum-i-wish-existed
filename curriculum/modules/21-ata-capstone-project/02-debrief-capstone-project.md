---
repo: ata-capstone-project (team)
activity: ata-capstone-project (team project)
concepts: [C67, C84, C68, C69, C70, C85, C72, C87, C86, C17, C15, C16, C18, C14, C09]
gap_types: [Contextual, Procedural, Environment]
status: draft
---

# Debrief — ata-capstone-project (team project)
**Source:** ata-capstone-project (team) / ata-capstone-project (team project) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [21](00-module.md)

## What you built
An events app: users create events, others attend, and only an event's creator may update it. A Spring Boot API, a Lambda
service for event creation, DynamoDB tables for events and users, a web frontend, and a CI/CD pipeline.

## Why it was designed this way
[ADDED] It's the P5 template, so the team's effort goes into the domain and the rules rather than into plumbing. Storing the
creator and attendees inside the event item (as JSON) means one read returns everything an event page needs, with no
joins, which suits DynamoDB.

## What to notice
- The authorization rule ("only the creator can update") lives in the service, not the controller, so every path to an update
  enforces it.
- Embedding vs referencing: attendees as a JSON list inside the event is fast to read, but every RSVP rewrites the whole
  item, and the 400 KB item limit caps attendance. That's a real trade-off to name in a design review.
- `400 BAD_REQUEST` is used for "does not exist". REST convention is `404 Not Found` for a missing resource.
- `addNewEvent` throws when "the lambda did not work response was an empty string", so failure modes of the remote call
  surface as HTTP errors.

## Where people get stuck
- Pipeline setup: repo name and username must be lowercase, and teammates must be added as collaborators first.
- AWS budget: use END LAB, and tear down dev deployments.

## Flags in the source
- Team repo, single commit (flag 12). Redundant setter annotations; commented-out duplicate test;
  commented-out template code. Deploy dependencies (flag 30).

## Connects forward
This is the end of the spine. The [curriculum index](../../00-curriculum.md) lists what to review, and the concept cards
cover every pattern used here.
