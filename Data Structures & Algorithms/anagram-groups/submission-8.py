class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            s_cnt = [0] * 26
            for c in s:
                s_cnt[ord(c) - ord('a')] += 1

            groups[tuple(s_cnt)].append(s)

        return list(groups.values())
        