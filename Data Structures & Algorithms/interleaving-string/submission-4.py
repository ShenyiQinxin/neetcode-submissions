class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1)+len(s2) != len(s3):
            return False
        # substrings from s1 and s2 can or not interleave to form substring s3 
        # dp at (r, c)
        dp = [[False] * (len(s2)+1) for _ in range(len(s1)+1)]
        dp[0][0] = True # '' '' ''

        for r in range(len(s1)+1):
            for c in range(len(s2)+1):
                if r > 0 and s1[r-1] == s3[c+r-1] and dp[r-1][c]:
                    dp[r][c] = True
                if c > 0 and s2[c-1] == s3[c+r-1] and dp[r][c-1]:
                    dp[r][c] = True
        return dp[-1][-1]


        