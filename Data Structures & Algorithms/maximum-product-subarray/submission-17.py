class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp_min = [0] * len(nums) # the max product of subarray ending at index i
        # dp_max = [0] * len(nums) # the min product of subarray ending at index i
        # dp_min[0] = dp_max[0] = nums[0]

        # for i in range(1, len(nums)):
        #     dp_min[i] = min(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
        #     dp_max[i] = max(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])

        # return max(dp_max)
        dp_min = dp_max = dp_p = nums[0]
        for i in range(1, len(nums)):
            tmp = dp_min
            dp_min = min(dp_min * nums[i], dp_max * nums[i], nums[i])
            dp_max = max(tmp * nums[i], dp_max * nums[i], nums[i])
            dp_p = max(dp_p, dp_max)

        return dp_p
        