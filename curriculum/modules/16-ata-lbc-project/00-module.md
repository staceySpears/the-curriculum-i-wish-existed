---
repo: ata-lbc-project (team)
activity: (project)
concepts: [C67, C84, C68, C69, C83, C86, C18, C14, C09]
gap_types: [Contextual, Procedural, Environment]
status: draft
---

# 16 — Learn and Be Curious team project: Book catalog

**Source repo:** `ata-lbc-project (team)` · **Kind:** team project · **Prerequisites:** 15

## Why this module exists
[ADDED] The first project where your team chooses the scope. The template (Spring Boot + Spring Data DynamoDB + webpack frontend + integration tests) is the same as P4. What's new is deciding what to build, splitting the work, and keeping one `main` branch green with several people pushing to it.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [spring-boot](../../concepts/spring-boot.md) — the template is P4 with the domain removed
- [rest-api-design](../../concepts/rest-api-design.md) — `/catalog` resource design
- [dynamodb-design-and-gsi](../../concepts/dynamodb-design-and-gsi.md) — two GSIs for author and title lookups
- [group-work](../../concepts/group-work.md) — roles, splitting work, merging
- [git-and-workflow](../../concepts/git-and-workflow.md) — branches and pull requests in a shared repo

## The activity
[ACTIVITY] README: "Follow the instructions in the course for completing the group LBC project." The repo is the boot-camp template plus the team's book-catalog domain.
- **API** (`BookController`, `@RequestMapping("/catalog")`): `POST /catalog`, `GET /catalog/isbn/{isbn}`, `GET /catalog/author/{author}`, `GET /catalog/title/{title}` (plus get-all, per `getAllBooks_twoBooksExist…`).
- **Data**: `BookRecord` on table `Books`, hash key `isbn`, GSIs `BOOKS_BY_TITLE_INDEX` (`title`) and `BOOKS_BY_AUTHOR_INDEX` (`author`). `BookRepository extends CrudRepository<BookRecord, String>` with derived queries `findByIsbn`, `findByAuthor`, `findByTitle`. `books_table.yaml` defines the CloudFormation table.
- **Rules**: `BookExistsException` when adding a duplicate ISBN (`addNewBook_bookAlreadyExists_throwsBookExistsException`).
- **Frontend**: `bookStore.html`, `pages/bookPage.js`, `api/bookClient.js`. The template's `example*` files are still present.
- Template leftovers: `Scheduler`, `CacheConfig`, `ExecutorServiceConfig` are commented out; `ExampleControllerTest` is entirely commented out.

## How to run it
From the repo root: `./gradlew test` runs unit tests (`Application/`) and integration tests (`IntegrationTests/`). Integration tests start the Spring app against local DynamoDB in Docker (`./local-dynamodb.sh` or Testcontainers via `DynamoDbInitializer`), so Docker must be running. The frontend (`Frontend/`) is a webpack app: `npm install`, then `npm run` the script in `package.json`. Deploying (`setupEnvironment.sh`, `createPipeline.sh`) needs AWS and a boot-camp pipeline template that may no longer exist.

## Module notes
[ADDED] This is a **team repo** owned by a teammate (inventory flag 12). Its history is a single commit, so it can't show who wrote which part. The debrief describes the code as it stands and makes no claim about authorship. Use it as a worked example of the template. Read `BookControllerTest` first: it's the most complete specification in the repo, and each test name is a requirement (`getBookByTitle_multipleBooksSameTitle_returnsBookList`).

## Flags in the source
- Team repo owned by a teammate; content may not be yours (flag 12). Single commit: authorship can't be determined.
- `books_table.yaml` keys the table on `"ISBN"`, but `BookRecord` maps the hash key to `"isbn"`. DynamoDB attribute names are case-sensitive, so a table deployed from this template and the code disagree on the key. The repo shows no create-table step for local DynamoDB, so it's unclear how the integration tests got a table. `getBookByTitle(@PathVariable("title") String author)` names the parameter `author` (flag 46).
- Template leftovers (`example*` frontend files, commented-out `Scheduler`/`CacheConfig`/`ExampleControllerTest`).

## After you finish
- [ata-lbc-project (team project)](02-debrief-lbc-project.md)
