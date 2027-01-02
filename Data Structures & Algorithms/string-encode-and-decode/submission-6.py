class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s))
            res += '#'
            res += s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        start = 0
        while start < len(s):
            pound = start + 1
            while s[pound] != '#':
                pound += 1
            sz = int(s[start:pound])
            word = s[pound+1:pound+1+sz]
            res.append(word)
            start = pound+1+sz
        return res



