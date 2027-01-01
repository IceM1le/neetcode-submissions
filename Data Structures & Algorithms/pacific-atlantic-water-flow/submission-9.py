class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n, m = len(heights), len(heights[0])
        pacific, atlantic = set(), set()
        def add_ocean(i, j, ocean):
            ocean.add((i, j))
            for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and heights[ni][nj] >= heights[i][j] and (ni, nj) not in ocean:
                    add_ocean(ni, nj, ocean)
        for i in range(n):
            add_ocean(i, 0, pacific)
            add_ocean(i, m - 1, atlantic)
        for j in range(m):
            add_ocean(0, j, pacific)
            add_ocean(n - 1, j, atlantic)
        return [list(x) for x in pacific & atlantic]