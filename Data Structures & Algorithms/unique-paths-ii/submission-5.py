class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        # dp = [[0] * n for _ in range(m)] # paths from start to (r, c)
        dp1 = [0] * n # a slot for each column and update row by row

        for r in range(m):
            for c in range(n):
                if obstacleGrid[r][c] == 1:
                    dp1[c] = 0
                elif r == 0 and c == 0:
                    dp1[0] = 1
                elif r == 0 and c > 0:
                    dp1[c] =  dp1[c-1]
                elif r > 0 and c == 0:
                    # dp1[0] = dp1[0]
                    continue
                else:
                    dp1[c] = dp1[c] + dp1[c-1]
        return dp1[-1]

        