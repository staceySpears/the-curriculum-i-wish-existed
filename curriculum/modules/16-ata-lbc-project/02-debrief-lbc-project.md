---
repo: ata-lbc-project (team)
activity: ata-lbc-project (team project)
concepts: [C67, C84, C68, C69, C83, C86, C18, C14, C09]
gap_types: [Contextual, Procedural, Environment]
status: draft
---

# Debrief — ata-lbc-project (team project)
**Source:** ata-lbc-project (team) / ata-lbc-project (team project) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [16](00-module.md)

## What you built
A book catalog service: add a book, look one up by ISBN, list books by author or by title, list all, with a browser page
on top.

## Why it was designed this way
[ADDED] One base-table key (`isbn`) for the exact lookup, and one GSI per other lookup (author, title). Spring Data turns a
method name like `findByAuthor` into a query, so the repository interface is three lines. The project is deliberately
small, so most of the effort goes into team process.

## What to notice
- Derived queries: Spring Data DynamoDB picks the GSI from the `@DynamoDBIndexHashKey` annotation on the field named in
  the method. Rename the field and the query silently changes.
- `findByTitle` returns a list because titles aren't unique (`multipleBooksSameTitle`); `findByIsbn` returns one record or
  `null`. The service returns `null` for an unknown ISBN (`findByIsbn_invalidIsbn_returnsNull`), and the controller turns
  that into 404 (`getBookByISBN_BookDoesNotExist_returnsNotFound`).
- The CloudFormation key-name mismatch (flag 46) is the kind of bug only a real deployment finds. Tests against a local
  table built some other way won't catch it.

## Where people get stuck
- Team process: two people editing `BookController` at once → merge conflicts. Split by layer or by endpoint and merge often.
- Leaving template code in place makes it harder to see what's yours.

## Flags in the source
- Team repo, single commit (flag 12). `ISBN`/`isbn` mismatch and misnamed path parameter (flag 46). Template leftovers.

## Connects forward
The capstone (module 21) uses the same template with more scope ([group-work](../../concepts/group-work.md),
[git-and-workflow](../../concepts/git-and-workflow.md)).
