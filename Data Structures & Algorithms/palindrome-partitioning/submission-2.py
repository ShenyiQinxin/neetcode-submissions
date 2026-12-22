class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def dfs(start):
            if start == len(s):
                res.append(path[:])
                return

            for end in range(start+1, len(s)+1):
                sub = s[start:end]
                if sub != sub[::-1]:
                    continue
                path.append(sub)
                dfs(end)
                path.pop()
                

        dfs(0)

        return res
        