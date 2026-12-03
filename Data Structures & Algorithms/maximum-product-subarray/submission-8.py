class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp_min = [0] * len(nums) # ... i
        dp_max = [0] * len(nums)
        dp_min[0] = dp_max[0] = nums[0]
        
        # 0 1 2 3
        # 2 4 -3 5

        for i in range(1, len(nums)):
            dp_max[i] = max(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
            dp_min[i] = min(dp_min[i-1] * nums[i], dp_max[i-1] * nums[i], nums[i])
            # print(dp_min)

        return max(dp_max)

        