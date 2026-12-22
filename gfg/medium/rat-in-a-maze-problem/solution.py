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