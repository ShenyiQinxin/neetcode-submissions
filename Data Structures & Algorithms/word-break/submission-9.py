class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s)+1)
        dp[0] = True # ''

        for end in range(len(s)+1):
            for start in range(end):
                # [start:end] neet
                #  4:8 code
                if dp[start] and s[start:end] in set(wordDict):
                    dp[end] = True

        return dp[len(s)]

        