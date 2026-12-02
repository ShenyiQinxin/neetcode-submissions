class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        # dp = [0] * len(nums)
        # dp[0] = nums[0]
        # dp[1] = max(nums[0], nums[1])
        # a: dp[i-2] b: dp[i-1]

        # for i in range(2, len(nums)):
        #     dp[i] = max(dp[i-2]+nums[i], dp[i-1])
        a = b = 0
        for n in nums:
            c = max(a+n, b)
            a = b 
            b = c

        # return dp[len(nums)-1]
        return b
        