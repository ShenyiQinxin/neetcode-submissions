class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n+1) for _ in range(m+1)] # the min number of ops to turn word1 first r letters to word2 first c letters
        dp[0][0] = 0 # word1 '', word2 ''

        # word1 'abc', word2 '', deletion
        for r in range(1, m+1):
            dp[r][0] = r 
        # word1 '', word2 'abc', insertion
        for c in range(1, n+1):
            dp[0][c] = c 

        for r in range(1, m+1):
            for c in range(1, n+1):
                if word1[r-1] == word2[c-1]:
                    dp[r][c] = dp[r-1][c-1] # w1 is 'abc'; w2 is 'abc'
                else: # replace, deletion, addition
                    dp[r][c] = 1 + min(dp[r-1][c-1], dp[r-1][c], dp[r][c-1])
        return dp[-1][-1]
        
        