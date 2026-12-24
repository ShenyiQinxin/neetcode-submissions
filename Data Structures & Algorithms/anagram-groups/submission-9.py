class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_map = defaultdict(list)

        for s in strs:
            s_count = [0] * 26
            for c in s:
                s_count[ord(c) - ord('a')] += 1

            anagrams_map[tuple(s_count)].append(s)

        return list(anagrams_map.values())

        