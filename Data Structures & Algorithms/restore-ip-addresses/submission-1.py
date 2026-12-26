class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []
        path = []

        def dfs(start):
            if len(path) == 4:
                if start == len(s):
                    res.append('.'.join(path))      
                return
            
            
            for end in range(start+1, min(len(s)+1, start+4)):
                if int(s[start:end]) > 255:
                    return
                if s[start:end][0] == '0' and len(s[start:end]) > 1:
                    return
                path.append(s[start:end])
                dfs(end)
                path.pop()

        dfs(0)
        return res
        