class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set1 = set(nums)
        max_cnt = 0
        for n in set1:
            
            if n-1 not in set1:
                nxt = n+1
                while nxt in set1:
                    nxt += 1
                max_cnt = max(nxt-n, max_cnt)
        return max_cnt



        