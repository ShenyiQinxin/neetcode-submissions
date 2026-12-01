class Solution:
    def climbStairs(self, n: int) -> int:

        dp = [0] * (n+1) # number of paths to the top at i 0, ..., n 
        dp[0] = 1 # the floor
        dp[1] = 1 # the stair 1
        # dp[2] = 2 # the stair 2

        for i in range(2, n+1):
            for j in [1, 2]:
                dp[i] += dp[i-j]

        return dp[n]
        