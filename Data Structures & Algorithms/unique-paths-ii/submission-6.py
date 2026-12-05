class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0] * n for _ in range(m)] # number of possible paths reaching (r, c)

        for r in range(m):
            for c in range(n):
                if obstacleGrid[r][c] == 1:
                    dp[r][c] = 0
                elif r == 0 and c == 0:
                    dp[0][0] = 1
                elif r == 0 and c > 0:
                    dp[0][c] = dp[0][c-1]
                elif r > 0 and c == 0:
                    dp[r][0] = dp[r-1][0]
                else:
                    dp[r][c] = dp[r][c-1] + dp[r-1][c]

        return dp[-1][-1]

        