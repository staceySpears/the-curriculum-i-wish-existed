---
repo: ata-code-puzzles-set-one (BreadthFirstSearch/CountingIslands, MazeRunner, WordSearch)
activity: 10 CountingIslands, MazeRunner, WordSearch
concepts: [C99, C100, C101]
gap_types: [Definitional, Procedural, Conceptual bridge]
status: draft
---

# Grids as graphs, and breadth-first search (BFS)
**Source:** ATA 10 BreadthFirstSearch/* (`Coordinate`: "An immutable class that represents coordinates within a 2D array in row:column coordinates") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Conceptual bridge

## The problem it solves
"What's the shortest way out of this maze?" "How many separate islands are on this map?" You could try every path, but
the number of paths explodes. If you treat each cell as a **node** connected to its neighbors, these become **graph**
problems, and **BFS** solves them in time proportional to the number of cells.

## Definition
- **Graph:** nodes (vertices) plus edges (connections). A **grid** is an implicit graph: cell `(r, c)` connects to its
  neighbors, either 4 (up/down/left/right) or 8 (including diagonals).
- **Bounds check:** a neighbor is valid only if `0 <= r < rows && 0 <= c < cols` (and not a wall, and not water, …).
- **BFS:** explore in **rings of increasing distance** from a start.
  1. Put the start in a **queue** and mark it **visited**.
  2. While the queue isn't empty: `poll` a node, then for each valid, unvisited neighbor, mark it visited and `offer` it.
- **Shortest path (unweighted):** the first time BFS reaches a node is via a shortest path. To rebuild the path, record
  each node's **parent** when you enqueue it, then walk back from the goal.
- **Connected components** (islands): loop over every cell, and each time you find unvisited land, increment the count and
  BFS (or DFS) to mark the whole island visited.
- **DFS** (depth-first): use a stack or recursion. It's fine for "reachable?" and components, and natural for word-search
  backtracking, but it does **not** give shortest paths.

## Mental model
BFS is **dropping a stone in a pond**: the ripple reaches every point at distance 1, then 2, then 3. The first ripple to
touch the exit took the shortest route. The **visited set** is chalk marks on the floor, so you never walk the same tile
twice.

## Minimal example
```java
// Fewest steps from top-left to bottom-right in a grid of '.' (open) and '#' (wall). -1 if unreachable.
static int shortestSteps(char[][] g) {
    int rows = g.length, cols = g[0].length;
    int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
    boolean[][] visited = new boolean[rows][cols];
    Deque<int[]> queue = new ArrayDeque<>();
    queue.offer(new int[]{0, 0, 0});                 // row, col, distance
    visited[0][0] = true;
    while (!queue.isEmpty()) {
        int[] cur = queue.poll();
        if (cur[0] == rows - 1 && cur[1] == cols - 1) return cur[2];
        for (int[] d : dirs) {
            int r = cur[0] + d[0], c = cur[1] + d[1];
            if (r >= 0 && r < rows && c >= 0 && c < cols && !visited[r][c] && g[r][c] == '.') {
                visited[r][c] = true;                  // mark when ENQUEUED, not when polled
                queue.offer(new int[]{r, c, cur[2] + 1});
            }
        }
    }
    return -1;
}
```

## When to use it
- **BFS:** shortest path in an unweighted graph or grid, "minimum number of moves", spreading processes (rot, fire),
  level-by-level traversal.
- **BFS or DFS:** counting regions or components, flood fill, reachability.
- **DFS/backtracking:** enumerating paths (word search), where you un-mark cells as you back out.

## When NOT to use it / alternatives
- **Weighted edges** (different costs per step): use Dijkstra's algorithm (a priority queue).
- When you only need "is it connected?" over many queries, union-find is faster.

## Common mistakes
- Marking visited when **polling** instead of when **enqueuing**, so the same cell is enqueued many times (slow, and can
  blow up memory).
- Missing bounds checks (`ArrayIndexOutOfBoundsException`) or swapping rows and columns (`x`/`y` vs `row`/`col`).
- Using 8 directions when the problem means 4, or the reverse. Read the spec. The shared `Direction` enum provides all
  8 ("the 8 horizontal, vertical, and diagonal directions"), so choose deliberately.
- Forgetting the empty-grid and no-path cases (the tests check `countIslands_emptyMap_returnsZero` and
  `findClosestExit_unReachableExit_returnsEmpty`).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 10 BreadthFirstSearch/CountingIslands**: `IslandCounter.countIslands()` over an `int[][]` map
  (tests: empty, all water, all island, three, five). This is connected components.
- [ACTIVITY] **ATA 10 BreadthFirstSearch/MazeRunner**: `findClosestExit` returns `Optional<MazeSpace>` (empty if none
  reachable, see [optional-and-null](optional-and-null.md)), and `findShortestPathToExit` returns the path, which needs
  parent tracking. `MazeGenerator` "generates maze graphs from maze patterns" using `Node<T>` with `getNeighbors()`.
  **Flag:** the `Node` Javadoc says "the type of value stored in the `TreeNode`", but the class is `Node` and the structure
  is a general graph, not a tree. A naming slip, harmless.
- [ACTIVITY] **ATA 10 BreadthFirstSearch/WordSearch**: `calculateWordCounts()` counts "how many ways (permutations) you can
  use the letters in the puzzle to spell each word". Despite the folder name, this is usually solved with DFS plus
  backtracking.
- *Bridge B04:* the queue from [stacks-and-queues](stacks-and-queues.md) drives BFS. *Bridge B05:* recursion on lists
  ([recursion](recursion.md)) becomes DFS on grids.

## Check yourself
1. Why does BFS find the shortest path in an unweighted grid?
2. Why mark a cell visited when you enqueue it rather than when you dequeue it?
3. How do you reconstruct the actual path, not just its length?
4. How does BFS count islands?
5. When would you choose DFS over BFS?

<details><summary>Answers</summary>

1. It explores in order of distance. The first time it reaches a cell is via the fewest steps.
2. Otherwise the same cell can be enqueued several times by different neighbors before it's processed.
3. Store each cell's parent when you enqueue it, then walk parents back from the goal and reverse.
4. Scan every cell. On unvisited land, count one island and BFS to mark all connected land visited.
5. When you need to enumerate or backtrack through paths (word search), or only need reachability and recursion is
   simpler. Never for unweighted shortest paths.
</details>
