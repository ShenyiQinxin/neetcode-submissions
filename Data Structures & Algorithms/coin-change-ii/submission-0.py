class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0] * (amount+1) # each amount has 0 ways to make
        dp[0] = 1 # no coin is a way to make up to the amount 0

        for c in coins:
            for a in range(c, amount+1):
                dp[a] += dp[a-c]

        return dp[-1]


        