class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        impossible = amount+1
        dp = [impossible] * (amount+1)
        dp[0] = 0
        
        for a in range(1, amount+1):
            for c in coins:
                if a-c >= 0:
                    dp[a] = min(dp[a-c]+1, dp[a])

        if dp[-1] == impossible:
            return -1
        return dp[-1]





        