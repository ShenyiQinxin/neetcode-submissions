class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp_min = [0] * len(nums) # ... i
        # dp_max = [0] * len(nums)
        # dp_min[0] = dp_max[0] = nums[0]
        
        # 0 1 2 3
        # 2 4 -3 5

        # for i in range(1, len(nums)):
        #     dp_max[i] = max(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
        #     dp_min[i] = min(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
        #     # print(dp_min)

        # return max(dp_max)

        res = min_p = max_p = nums[0]

        for i in range(1, len(nums)):
            min_temp = min_p
            min_p = min(min_p*nums[i], max_p*nums[i], nums[i])
            max_p = max(min_temp*nums[i], max_p*nums[i], nums[i])
            res = max(res, max_p)

        return res




        