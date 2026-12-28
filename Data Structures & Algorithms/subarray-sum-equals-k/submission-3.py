class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        map1 = {0: 1}

        prefix = 0
        cnt = 0
        for n in nums:
            prefix += n
            if prefix-k in map1:
                cnt += map1[prefix-k]
            map1[prefix] = map1.get(prefix, 0) + 1
        return cnt
        