class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def is_grid(i, j):
            if grid[i][j] == "1":
                grid[i][j] = 0
                for di, dj in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] == "1":
                        is_grid(ni, nj)
        res = 0
        n, m = len(grid), len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    is_grid(i, j)
                    res += 1
        return res