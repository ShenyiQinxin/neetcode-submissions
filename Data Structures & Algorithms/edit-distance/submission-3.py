class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n+1) for _ in range(m+1)] # min opts from word1 to word2

        # when word1 is 'cat', word2 is ''
        for r in range(1, m+1): # it takes r delete from 'cat' to ''
            dp[r][0] = r 

        # word1 is '', word2 is 'cat'
        for c in range(1, n+1): # it takes c insert from '' to 'cat'
            dp[0][c] = c

        for r in range(1, m+1):
            for c in range(1, n+1): #'cat' 'cab'
                if word1[r-1] == word2[c-1]:
                    dp[r][c] = dp[r-1][c-1]
                else: # replace from word1, delete from word1, insert from word1
                    dp[r][c] = 1 + min(dp[r-1][c-1], dp[r-1][c], dp[r][c-1])
        return dp[-1][-1]
       

        