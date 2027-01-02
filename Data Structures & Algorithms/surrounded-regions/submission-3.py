class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])
        edges = set()
        res = set()
        for i in range(n):
            edges.add((i, 0))
            edges.add((i, m - 1))
        for j in range(m):
            edges.add((0, j))
            edges.add((n - 1, j))
        def sur_region(i, j):
            region.add((i, j))
            for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and board[ni][nj] == 'O' and (ni, nj) not in region:
                    sur_region(ni, nj)
        for i in range(1, n - 1):
            for j in range(1, m - 1):
                if board[i][j] == 'O' and (i, j) not in res:
                    region = set()
                    sur_region(i, j)
                    if len(region & edges) > 0:
                        res.update(region)
                    else:
                        for ri, rj in region:
                            board[ri][rj] = 'X'        