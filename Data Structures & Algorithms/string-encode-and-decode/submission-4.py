class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            n = str(len(s))
            res += n
            res += '#'
            res += s
        return res



    def decode(self, s: str) -> List[str]:
        res = []
        n = len(s)
        start = 0
        while start < n:
            pound = start + 1
            while s[pound] != '#':
                pound += 1
            str_len = int(s[start:pound])
            word = s[pound+1:pound+1+str_len]
            res.append(word)
            start = pound+1+str_len
        return res
