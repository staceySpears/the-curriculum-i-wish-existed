---
repo: ata-code-puzzles-set-one
activity: GettingStarted/BalancedParens, GettingStarted/Coins, BreadthFirstSearch/MazeRunner, BreadthFirstSearch/CountingIslands, BreadthFirstSearch/WordSearch, ExpandingWindow/KRepeatingElements, ExpandingWindow/MinimumWindow
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# 10 — Code puzzles I: framework, BFS, expanding windows

**Source repo:** `ata-code-puzzles-set-one` · **Kind:** puzzle set (7) · **Prerequisites:** 09

## Why this module exists
[ADDED] Interview-style problems, taught as a *process* (understand → examples → brute force → optimize → test) rather than as tricks. Each group introduces one reusable pattern: stack matching, hash lookup, BFS on a grid, and the expanding window.

## Read first (pre-lessons)
- [problem-solving](../../concepts/problem-solving.md) — the framework the GettingStarted drills are named after (I do / we do / you do)
- [grids-and-bfs](../../concepts/grids-and-bfs.md) — grids as graphs, `Direction`, queue + visited, parent map for paths
- [window-techniques](../../concepts/window-techniques.md) — expanding window: grow right, shrink left while invalid

**Module-local lessons:**
- [Hash-based lookup](01-pre-hash-lookup.md) — Coins turns an O(n²) pair search into O(n)

## Revisit
- [big-o](../../concepts/big-o.md) — every puzzle starts with brute-force cost
- [stacks-and-queues](../../concepts/stacks-and-queues.md) — stack for BalancedParens, queue for BFS
- [maps-and-sets](../../concepts/maps-and-sets.md) — visited sets, frequency maps, `Map<String, Long>` counts

## The activity
[ACTIVITY]
- **GettingStarted/BalancedParens**: "Drills to apply the problem-solving framework on variations of the Balanced Parentheses problem." Three methods: `instructorMethodHere` (I do), `ourMethodHere` (we do), `yourMethodHere` (you do), each with its own validation test. The variants' rules aren't in the repo; they are reconstructed from the tests (the you-do variant treats a colon immediately before a bracket as an emoticon and ignores the bracket).
- **GettingStarted/Coins**: "Use this to explore solutions to the Pair-Sum interview problem. Kenzie uses a virtual currency, Kenzie Coins…". `anyPairSumsToBalance(balance, values)` ("Determine *whether* any two values… adds up") and `findPairsThatSumToBalance` ("Find all the pairs…"); values "May contain duplicates".
- **BreadthFirstSearch/MazeRunner**: `findClosestExit(MazePattern)` → `Optional<MazeSpace>`, and `findShortestPathToExit` → `List<MazeSpace>`. `MazeGenerator` "generates maze graphs from maze patterns" of `Node<MazeSpace>`.
- **BreadthFirstSearch/CountingIslands**: `IslandCounter.countIslands()` on an `int[][]` map; tests from empty to `FIVE_ISLAND_MAP`.
- **BreadthFirstSearch/WordSearch**: `WordSearcher.calculateWordCounts()` → `Map<String, Long>` for a grid and word list (sample puzzles `SORE_SEARCH`, abracadabra, frozen village).
- **ExpandingWindow/KRepeatingElements**: `kRepeatingElements(String s, int k)` → `int`, "a problem that can be solved using the Expanding Window Technique."
- **ExpandingWindow/MinimumWindow**: `minimumWindowSubstring(String s, String t)` → `String`.
- Shared model in each BFS package: `Coordinate` ("An immutable class that represents coordinates within a 2D array"), `Direction` ("the 8 horizontal, vertical, and diagonal directions"), `Node<T>`.

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew gettingstarted-balancedparens-i-do-test` per the repo README. Also `gettingstarted-balancedparens-we-do-test`, `-you-do-test`, `gettingstarted-coins-test`, `breadthfirstsearch-mazerunner-findclosestexit-test`, `-findshortestpath-test`, `breadthfirstsearch-mazerunner-app` (runs `main`), `breadthfirstsearch-countingislands-test`, `breadthfirstsearch-countingislands-app`, `breadthfirstsearch-wordsearch-test`. `expandingwindow-krepeatingelements-test`, `expandingwindow-minimumwindow-test`. No AWS. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] All seven methods are checked in as unimplemented stubs, so this repo is a clean practice set. Work every puzzle through the framework on paper first: restate the problem, do two examples by hand (one edge case), write the brute force and its Big-O, then improve it. BFS template: queue the start, mark it visited *when you enqueue it* (not when you dequeue it), and for each dequeued node enqueue its unvisited, passable neighbors. For shortest paths, record `parent[neighbor] = current` and walk back from the exit.

## Flags in the source
- All seven activities' checked-in methods are unimplemented stubs (`return false`, `return 0`, `Optional.empty()`, `-1`, `""`), so the tests fail as checked in (flag 43).
- BalancedParens variant rules lived on the LMS; the curriculum reconstructs them from the tests and labels them as reconstructed.
- `KRepeatingElements` Javadoc example says `result = aaa` but the method returns `int`; the problem isn't solvable with a plain expanding window as worded. `Node` Javadoc says "`TreeNode`" (flag 34).

## After you finish
- [GettingStarted/BalancedParens](02-debrief-balanced-parens.md)
- [GettingStarted/Coins](02-debrief-coins.md)
- [BreadthFirstSearch/MazeRunner](02-debrief-maze-runner.md)
- [BreadthFirstSearch/CountingIslands](02-debrief-counting-islands.md)
- [BreadthFirstSearch/WordSearch](02-debrief-word-search.md)
- [ExpandingWindow/KRepeatingElements](02-debrief-k-repeating-elements.md)
- [ExpandingWindow/MinimumWindow](02-debrief-minimum-window.md)
