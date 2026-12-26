class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        max_size = 0
        self.cur = 0
        def is_grid(i, j):
            if grid[i][j] == 1:
                grid[i][j] = 0
                self.cur += 1
                for di, dj in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] == 1:
                        is_grid(ni, nj)
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    self.cur = 0
                    is_grid(i, j)
                    max_size = max(max_size, self.cur)
        return max_size