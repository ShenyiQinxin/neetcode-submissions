class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, subfix = 1, 1
        total = [1] * len(nums)

        for i in range(len(nums)):
            total[i] = prefix
            prefix *= nums[i]

        for i in range(len(nums)-1, -1, -1):
            total[i] *= subfix
            subfix *= nums[i]
        return total

        