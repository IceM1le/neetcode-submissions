class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])
        visited = set()
        def sur_region(i, j):
            visited.add((i, j))
            for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and board[ni][nj] == 'O' and (ni, nj) not in visited:
                    sur_region(ni, nj)
        for i in range(n):
            if board[i][0] == 'O':
                sur_region(i, 0)
            if board[i][m - 1] == 'O':
                sur_region(i, m - 1)
        for i in range(m):
            if board[0][i] == 'O':
                sur_region(0, i)
            if board[n - 1][i] == 'O':
                sur_region(n - 1, i)
        for i in range(n):
            for j in range(m):
                if board[i][j] == 'O' and (i, j) not in visited:
                    board[i][j] = 'X'