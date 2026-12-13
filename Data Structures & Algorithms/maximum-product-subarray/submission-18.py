class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = curr_min = 1
        max_prod = float('-inf')

        for n in nums:
            curr_max_old = curr_max
            curr_max = max(curr_max * n, curr_min * n, n)
            curr_min = min(curr_max_old * n, curr_min * n, n)
            max_prod = max(max_prod, curr_max)
        return max_prod

