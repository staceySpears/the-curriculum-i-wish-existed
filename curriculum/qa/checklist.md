---
repo: all
activity: all
concepts: []
gap_types: []
status: draft
---

# Phase 6 — QA checklist

[ADDED] Results of the final consistency pass. Re-run the mechanical checks with `python3 qa/check.py .` from `curriculum/`.

## 1. Mechanical checks

| Check | Method | Result |
|---|---|---|
| Every relative link resolves | `qa/check.py` over all `.md` files | ✅ 220 files, 0 broken |
| Every file has frontmatter (`repo`, `activity`, `concepts`, `gap_types`, `status`) | `qa/check.py` | ✅ 0 missing (`README.md` exempt) |
| Every concept ID in frontmatter exists in [concepts.md](../inventory/concepts.md) | `comm` of used IDs vs defined IDs | ✅ 0 unknown |
| Every concept card is listed in the [curriculum index](../00-curriculum.md) | grep | ✅ 57/57 |
| Every concept card is linked from at least one module | grep | ✅ 57/57 |
| Every flag number cited in a module/card exists in [inventory.md](../inventory/inventory.md) | grep `flag N`, N ≤ 48 | ✅ |
| Every activity path named in ATA frontmatter exists in its repo | `ls -d` against the clones | ✅ (`IntegrationTestPlan.md` is a file; "Tasks 1–4" is a label) |

## 2. No orphan activities

Every inventory row has exactly one debrief, and every debrief is linked from its module page.

| Track | Inventory rows | Debriefs | Modules |
|---|---|---|---|
| Foundations | 29 | 29 | F01–F29 |
| ATA | 70 | 70 | 01–21 |
| **Total** | **99** | **99** | 50 |

Per-module ATA counts match the ledger row by row (1, 3, 4, 3, 5, 4, 1, 3, 8, 7, 1, 7, 4, 1, 1, 1, 6, 6, 2, 1, 1).

**Fixed during QA:** the ledger said *71 ATA / 100 total*, but its rows sum to 70. Corrected in
[inventory.md](../inventory/inventory.md), [gaps.md](../inventory/gaps.md), and [00-curriculum.md](../00-curriculum.md).

## 3. Every lesson links to a real activity

- Each module page's **The activity** section quotes the repo's own files (`[ACTIVITY]`), and each debrief's header names
  `repo / activity`. All paths were checked against the clones (table above).
- Every quotation in modules 08–21 was re-read against the source before commit. Corrections made while doing so:
  EventPlanner `DeleteMemberActivity` wording, the "canceled event" model, ExpandingWindow Gradle tasks, week-20 shipping
  `local-dynamodb.sh`, LBC table-creation claim, capstone `EventRecord` annotations.

## 4. Bridges B01–B19

Each bridge appears in the card named under "Written in" in [00-curriculum.md](../00-curriculum.md#bridges-where-theyre-written)
and is linked from the listed cards. **Fixed during QA:** B05 was missing from [lists](../concepts/lists.md); added.

## 5. No contradictions

Cards were cross-checked against the debriefs written after them.

| Found | Fix |
|---|---|
| [lists](../concepts/lists.md) said you write `get` in ATA 08 LinkedList; it's provided | Card corrected |
| [caching](../concepts/caching.md) answer key said `expireAfterAccess` bounds staleness; the ATA 12 KenzieGaming debrief explains why it doesn't | Card corrected |
| Concept IDs in modules 09, 11, 12, 14 used C17 (CI/CD) where C15 (CloudFormation) was meant, and omitted C09/C10 (integration/introspection tests) | Frontmatter corrected |

Checked and consistent: `Limit` = items *evaluated* (dynamodb card, ATA 09 debriefs, flag 40); Dagger `@Provides` rules
(dependency-injection card, ATA 11); Bank checked/unchecked exceptions (exceptions card, ATA 05).

## 6. No undefined terms

Heuristic: each technical term the debriefs rely on must be defined in a concept card or a module-local pre-lesson. A
term list of ~50 (GSI, TTL, cache-aside, projection, erasure, `TypeReference`, `@Provides`, flood fill, …) was grepped.
**Fixed during QA:** definitions added for *fan-out/fan-in* and *check-then-act* ([concurrency](../concepts/concurrency.md)),
*connection pool / `JedisPool`* ([caching](../concepts/caching.md)), *derived queries*
([spring-boot](../concepts/spring-boot.md)), and *Testcontainers* ([test-types](../concepts/test-types.md)). *Parent map*
and *lazy paginated list* were already defined (grids-and-bfs, dynamodb) under different wording.

Limit: this is a grep, not a proofread. A term used once, in passing, could still slip through.

## 7. Known limitations (not errors to fix)

- **Task text lived on the LMS.** 6 of 70 ATA activities ship markdown instructions. Elsewhere, tasks are reconstructed
  from test names and code comments, and each reconstruction is labelled.
- **Modules without new cards** (14, 15, 16, 19, 20, 21): the pre-lesson is the *Revisit* list. These activities apply
  earlier concepts and introduce none.
- **Learner code is left as checked in** (flags 25, 33, 39, 41–45, 47, 48). Per the brief, activity code isn't modified
  unless broken, and it isn't "fixed" in place even then. Debriefs describe the correct approach instead.
- **Team repos** (16, 21) are single commits by teammates. No authorship claims are made (flag 12).
- **Cloud dependencies**: AWS stacks, Vocareum sessions, boot-camp S3 pipeline templates, and Amazon-internal tooling
  (RDE, Conduit) may be gone (flags 6, 9, 24, 30). Each module's *How to run it* says what still works locally.
- **F11 mad-libs** has no instructions or solution. Its lessons are marked reconstructed (flag 22).

## 8. Flag index

48 source flags, numbered in [inventory.md](../inventory/inventory.md#flags-found-not-fixed): copy-paste and Javadoc errors (1–8, 10, 13–21,
26, 27, 31, 34–37), internal or dead references (6, 9, 24, 30), redundancy (11), team-repo ownership (12), learner-notes
present (23), missing instructions (22), learner code that fails its own tests or has logic bugs (25, 33, 39, 41–48), API/doc mismatches (28, 29, 32,
38, 40).
