class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [float('inf')] * (n+1) #the mininum cost to reach stair i
        dp[0] = 0 # the min cost to reach stair 0
        dp[1] = min(cost[0], 0)

        for i in range(2, n+1):
            for j in [1, 2]:
                dp[i] = min(dp[i], dp[i-j]+cost[i-j])
                
        return dp[n]



        