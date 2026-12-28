class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        value_idx = {0: -1}
        prefix = 0
        length = 0
        for i, n in enumerate(nums):
            if n == 0:
                n = -1
            prefix += n
            if prefix in value_idx:
                length = max(length, i - value_idx[prefix])
            else:
                value_idx[prefix] = i
        return length
            

        
