class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp_min = [0] * len(nums)
        # dp_max = [0] * len(nums)
        # dp_min[0] = dp_max[0] = nums[0]

        # for i in range(1, len(nums)):
        #     dp_min[i] = min(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
        #     dp_max[i] = max(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])

        # return max(dp_max)

        dp_min = dp_max = nums[0]
        max_p = nums[0]

        for i in range(1, len(nums)):
            dp_min_temp = dp_min
            dp_min = min(dp_min * nums[i], dp_max * nums[i], nums[i])
            dp_max = max(dp_min_temp * nums[i], dp_max * nums[i], nums[i])
            max_p = max(max_p, dp_max)

        return max_p



        
        