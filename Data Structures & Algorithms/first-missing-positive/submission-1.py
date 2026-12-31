class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        i = 0
        while i < len(nums):
            home = nums[i] - 1
            if 0 <= home < len(nums) and nums[i] != nums[home]:
                nums[i], nums[home] = nums[home], nums[i]
            else:
                i += 1
        for i in range(len(nums)):
            n = i+1
            if nums[i] != n:
                return n
        return len(nums)+1
        