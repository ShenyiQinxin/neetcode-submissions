class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        # dp = [[0] * n for _ in range(m)] # number of paths to reach bottom right cell (-1, -1)
        dp1 = [0] * n # a slot for each column, rows updated row by row


        for r in range(m):
            for c in range(n):
                if obstacleGrid[r][c] == 1:
                    dp1[c] = 0 # no path can go through [r, c]
                elif r == 0 and c == 0:
                    dp1[0] = 1
                elif r == 0 and c > 0:
                    dp1[c] = dp1[c-1] # only comes from the left
                elif r > 0 and c == 0:
                    # dp1[0] = dp1[0] # only comes from the above
                    continue
                else:
                    dp1[c] = dp1[c] + dp1[c-1]
        return dp1[-1]


        