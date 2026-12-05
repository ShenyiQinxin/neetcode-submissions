class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        # dp = [[0] * n for _ in range(m)]
        dp1 = [0] * n # a slot for each column and update row by row

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    dp1[0] = grid[0][0]
                elif r > 0 and c == 0:
                    dp1[0] = dp1[0] + grid[r][0]
                elif r == 0 and c > 0:
                    dp1[c] = dp1[c-1] + grid[0][c]
                else:
                    dp1[c] = min(dp1[c], dp1[c-1]) + grid[r][c]
        return dp1[-1]
        