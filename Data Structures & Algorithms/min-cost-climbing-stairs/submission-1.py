class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [float('inf')] * (n+1) # the min cost to reach the ith stair 0, ... , n
        dp[0] = 0 # the cost to reach the floor is 0
        dp[1] = min(cost[0], 0) # the cost to reach the stair 1
        
        for i in range(2, n+1):
            for j in [1, 2]:
                dp[i] = min(dp[i], dp[i-j]+cost[i-j])
                
        return dp[n]
                

        