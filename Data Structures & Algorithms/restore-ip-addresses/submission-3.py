class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res, path = [], []

        def dfs(start):
            if start == len(s):
                if len(path) == 4:
                    res.append('.'.join(path))
                return
            
            for end in range(start+1, min(start+4, len(s)+1)):
                if (int(s[start:end]) > 255 or (s[start:end][0] == '0' and len(s[start:end]) > 1)):
                    continue
                path.append(s[start:end])
                dfs(end)
                path.pop()
                
      

        dfs(0)
        return res
        