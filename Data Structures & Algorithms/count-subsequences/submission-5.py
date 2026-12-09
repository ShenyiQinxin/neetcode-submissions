class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [[0] * (len(s)+1) for _ in range(len(t)+1)]
        dp[0] = [1] * (len(s)+1) # t is '', ways to form from s 

        for r in range(1, len(t)+1):
            for c in range(1, len(s)+1):
                # not pick s[c]
                dp[r][c] = dp[r][c-1]
                # pick s[c]
                if s[c-1] == t[r-1]:
                    dp[r][c] += dp[r-1][c-1]

        return dp[-1][-1]


        