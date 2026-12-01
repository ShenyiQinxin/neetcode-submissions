class Solution:
    def climbStairs(self, n: int) -> int:

        dp = [0] * (n+1) # number of paths reach the stair i 0, ... n
        dp[0] = 1 # the floor
        dp[1] = 1 # the stair 1

        for i in range(2, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]

        