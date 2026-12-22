# Rat in Maze

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a square binary matrix **maze[][]**  containing values **0** and **1**, find all possible paths for a rat to travel from the top-left cell to the bottom-right cell. The rat can move in four directions: up(U), down(D), left(L), and right(R).

- 1 represents an open cell through which the rat can move.
- 0 represents a blocked cell that cannot be traversed.

The rat can move only through open cells and cannot visit the same cell more than once in a path. Return all valid paths as strings consisting of 'U', 'D', 'L', and 'R', representing the sequence of moves taken by the rat.

 **Note:** Return the paths in lexicographically increasing order. If no valid path exists, return an empty list.

 **Examples:** 

```
Input: maze[][] = [[1, 0, 0, 0], [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1, 1]]
Output: ["DDRDRR", "DRDDRR"]
Explanation: There are two valid paths from the source cell (0, 0) to the destination cell (3, 3).

``` ```
Input: maze[][] = [[1, 0], [1, 0]]
Output: []
Explanation: No path exists as the destination cell (1, 1) is blocked.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-22T09:05:54.970Z  

```py
class Solution:
    def ratInMaze(self, maze: list[list[int]]) -> list[str]:
        n = len(maze)

        # If start or destination cell is blocked, no path exists
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return []

        result = []
        visited = [[False] * n for _ in range(n)]

        # Directions in lexicographical order: D, L, R, U
        # (since 'D' < 'L' < 'R' < 'U' alphabetically)
        directions = [
            ('D', 1, 0),
            ('L', 0, -1),
            ('R', 0, 1),
            ('U', -1, 0),
        ]

        def dfs(r: int, c: int, path: str) -> None:
            # Reached the destination
            if r == n - 1 and c == n - 1:
                result.append(path)
                return

            visited[r][c] = True

            for move, dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (0 <= nr < n and 0 <= nc < n
                        and maze[nr][nc] == 1
                        and not visited[nr][nc]):
                    dfs(nr, nc, path + move)

            # Backtrack so this cell can be used in other paths
            visited[r][c] = False

        dfs(0, 0, "")
        return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/rat-in-a-maze-problem/1)