class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [float('inf')] * (n+1) # the cost to reach stair i 0... n
        dp[0] = 0
        dp[1] = min(0, cost[0])

        for i in range(2, n+1):
            for j in [1, 2]:
                dp[i] = min(dp[i], dp[i-j] + cost[i-j])
                
        return dp[n]
        