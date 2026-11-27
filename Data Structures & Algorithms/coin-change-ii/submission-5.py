class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # 4 -- 1 1 2
        #.     2 1 1
        dp = [0] * (amount+1)
        dp[0] = 1


        for c in coins:
            for a in range(c, amount+1):
                dp[a] = dp[a] + dp[a-c]
                
        return dp[-1]

        