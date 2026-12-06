class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        dp = [[0] * (n+1) for _ in range(m+1)] # min number of ops for w1 from 0 to r be the same with w2 from 0 to c 

        dp[0][0] = 0 # w1 '' ; w2 ''

        # w1 'abc', w2 ''
        for r in range(1, m+1):
            dp[r][0] = r # delete

        # w2 '', w1 'abc'
        for c in range(1, n+1):
            dp[0][c] = c # insert

        # w1 'abcn' w2 'abcde'
        for r in range(1, m+1):
            for c in range(1, n+1):
                if word1[r-1] == word2[c-1]: #'abc' 'fgc'
                    dp[r][c] = dp[r-1][c-1]
                else: # w1 'abe' w2 'ab'
                    dp[r][c] = 1 + min(dp[r-1][c-1], dp[r][c-1], dp[r-1][c])
        return dp[-1][-1]


        