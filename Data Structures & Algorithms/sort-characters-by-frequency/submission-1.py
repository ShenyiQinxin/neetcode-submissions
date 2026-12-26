class Solution:
    def frequencySort(self, s: str) -> str:
        s_map = Counter(s)
        s_sorted = s_map.most_common()
        res = []
    
        res.extend(k*v for k, v in s_sorted)
        return ''.join(res)

        