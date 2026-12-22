class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def isPalindrome(s):
            return s == s[::-1]

        def dfs(start):
            if len(s) == start:
                res.append(path[:])
                return
            
            for end in range(start+1, len(s)+1):
                if not isPalindrome(s[start:end]):
                    continue
                path.append(s[start:end])
                dfs(end)
                path.pop()



        dfs(0)
        return res
        