---
repo: every GroupWork / GroupActivity folder; ata-lbc-project; ata-capstone-project
activity: 02 SubscribeAndSave, 03 BigSpender, 04 ShoppingAdvisor, 05 RackMonitor, 06 AmazonScout, 09 KenzieJavaCompiler, 12 IceCream, 13 KenzieEventPlanner, 17 Groupwork, 16 LBC, 21 capstone
concepts: [C18]
gap_types: [Definitional, Procedural, Assumed prerequisite]
status: draft
---

# Group Work: roles and collaborating on one codebase
**Source:** every `GroupWork/` and `GroupActivity/` folder; ATA 13 EventPlanner README (mentions a "recorder") · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Assumed prerequisite

## The problem it solves
Four people at one problem tend to do one of two things: one person types while three watch, or four people edit the
same file and overwrite each other. Neither teaches anyone anything. Explicit roles and a rotation make everyone think
and keep one coherent line of work.

## Definition
*(ATA vocabulary: **Group Work** and **Group Activity** are used interchangeably for team exercises.)*

| Role | Does | Doesn't |
|---|---|---|
| **Driver** | types; the only one at the keyboard | decide alone |
| **Navigator** | decides the next step, reads code and docs, spots mistakes | type |
| **Recorder** | writes down decisions, questions, answers (design files such as `gsiDesign.txt`) | let decisions go unrecorded |
| **Reviewer/Tester** | runs the tests, checks against the instructions, asks "what about…?" | rubber-stamp |

**Rotation:** swap roles at each Phase boundary or every 15–20 minutes.

For multi-week team repos (Modules 16 and 21) add **branches + pull requests**: each person works on a branch, opens a
PR, and someone else reviews before merge ([git-and-workflow](git-and-workflow.md)).

## Mental model
**Pair/mob programming is thinking out loud with one keyboard.** The navigator thinks a step ahead, the driver thinks
about the current line, and the recorder keeps the team's memory.

## Minimal example
A 60-minute Group Activity with 3 Phases and 4 people:
- 0–5 min: everyone reads the instructions. The recorder writes the goal in one sentence.
- Phase 1 (A drives, B navigates, C records, D tests) → swap.
- Phase 2 (B drives, C navigates, D records, A tests) → swap.
- Phase 3 … End: the recorder reads back decisions and open questions.

## When to use it
- Any exercise labeled Group Work / Group Activity.
- Unfamiliar codebases, where more eyes find the path faster ([reading-unfamiliar-code](reading-unfamiliar-code.md)).
- Design decisions (table and index design), where discussion is the point.

## When NOT to use it / alternatives
- Rote tasks with no decisions. Split them and work in parallel on separate branches.
- Don't let the strongest person drive the whole time. The team finishes faster and learns less.

## Common mistakes
- Not rotating.
- Everyone editing locally and then fighting merge conflicts. Use one driver, or branches.
- No record of why a design was chosen.
- Solving it quietly ahead of the group.

## How it shows up in this boot camp
- [ACTIVITY] Group exercises in Modules 02, 03, 04, 05, 06, 09, 12, 13, 17 (see each module page), and the team
  projects LBC (16) and capstone (21), whose repos are owned by teammates (inventory flag 12).
- [ACTIVITY] The **ATA 13 KenzieEventPlanner README** refers to the recorder role without defining it. That's why this
  card exists (trap list, gaps.md).

## Check yourself
1. What does the navigator do that the driver doesn't?
2. Why rotate at Phase boundaries?
3. Two teammates edited `EventDao.java` at the same time on `main`. What practice prevents that next time?
4. What should the recorder produce by the end?

<details><summary>Answers</summary>

1. Decides the next step and reviews as code is written, without typing.
2. Everyone gets hands-on time, and a fresh driver re-reads the code, which catches assumptions.
3. One driver at a time, or separate branches merged through pull requests.
4. A short record of decisions, rationale, and open questions (e.g. the filled-in `gsiDesign.txt`).
</details>
