class Solution:
    def frequencySort(self, s: str) -> str:
        s_map = Counter(s)
        s_sorted = s_map.most_common()
        res = []
        for e in s_sorted:
                res.append(e[0]*e[1])
        return ''.join(res)

        