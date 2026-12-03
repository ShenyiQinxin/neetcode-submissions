class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(nums):
            a = b = 0 # a: dp[i-2] b: dp[i-1]
            for n in nums:
                c = max(a+n, b)
                a = b 
                b = c
            return b

        if len(nums) == 1:
            return nums[0]

        return max(helper(nums[:-1]), helper(nums[1:]))

        