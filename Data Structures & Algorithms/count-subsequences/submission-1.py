class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        #   * c a a a t    --> s
        # * 1 1 1 1 1 1
        # c 0 1 1 1 1 1  
        # a 0 0 1 2 3 3
        # t 0 0 0 0 0 3

        # |
        # v
        # t
        dp = [[0] * (len(s)+1) for _ in range(len(t)+1)]
        dp[0] = [1] * (len(s)+1) # 1 way to form '' from any prefix of s 

        for r in range(1, len(t)+1):
            for c in range(1, len(s)+1):
                dp[r][c] = dp[r][c-1] # skip s[c]
                if t[r-1] == s[c-1]:
                    dp[r][c] += dp[r-1][c-1] # we add the count from before 
        return dp[len(t)][len(s)]





        