class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        i = 0
        res = []
        while i < len(nums):
            home = nums[i]-1
            if nums[i] != nums[home]:
                nums[i], nums[home] = nums[home], nums[i]
            else:
                i += 1
        for i in range(len(nums)):
            if nums[i] - 1 != i:
                res.append(nums[i])
        return res
