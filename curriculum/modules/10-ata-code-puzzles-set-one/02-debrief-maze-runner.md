---
repo: ata-code-puzzles-set-one
activity: BreadthFirstSearch/MazeRunner
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — BreadthFirstSearch/MazeRunner
**Source:** ata-code-puzzles-set-one / BreadthFirstSearch/MazeRunner · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
BFS from a maze entrance to the nearest exit (`findClosestExit`) and the path to it (`findShortestPathToExit`).

## Why it was designed this way
[ADDED] BFS explores in rings of equal distance, so the first exit it reaches is the closest one. That's why BFS (not DFS)
answers shortest-path questions on unweighted graphs.

## What to notice
- `MazeGenerator.generateMaze(pattern)` already turns the int grid into `Node<MazeSpace>` neighbors and returns
  `Optional<Node<MazeSpace>>`. Empty means no entrance (`…_noEntrance_returnsEmpty`).
- Mark visited on enqueue. Otherwise a node can be queued many times through different neighbors.
- Path: keep `Map<Node, Node> parent`. When you reach the exit, walk the parents back to the entrance, then reverse.
- Unreachable exit: the queue empties without finding one, so return `Optional.empty()` / an empty list.

## Where people get stuck
- Using a stack by accident (`push`/`pop`), which turns the search into DFS: it finds *an* exit, not the closest.

## Flags in the source
- Stub methods (flag 43). `Node` Javadoc mentions "`TreeNode`" (flag 34).

## Connects forward
[grids-and-bfs](../../concepts/grids-and-bfs.md); CountingIslands reuses BFS as a "flood fill".
