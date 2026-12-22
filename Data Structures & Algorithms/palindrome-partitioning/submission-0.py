class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        substrs = []

        def isPalindrome(subs):
            return subs == subs[::-1]

        def dfs(start):
            if start == len(s):
                res.append(substrs[:])
                return

            for end in range(start+1, len(s)+1):
                if not isPalindrome(s[start:end]):
                    continue
                substrs.append(s[start:end])
                dfs(end)
                substrs.pop()
                


        dfs(0)

        return res

        