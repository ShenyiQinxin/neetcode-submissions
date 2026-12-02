class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        # dp = [0] * len(nums)
        # dp[0] = nums[0]
        # dp[1] = max(nums[0], nums[1])
        a = b = 0 # a is the rob i-2, b is the rob i-1

        for n in nums:
            c = max(a+n, b)
            a = b
            b = c   
            

        return b



        