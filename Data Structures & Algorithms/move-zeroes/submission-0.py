class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        11089
        """
        write = 0
        for scaner in range(len(nums)):
            if nums[scaner] != 0:
                nums[write], nums[scaner] = nums[scaner], nums[write]
                write += 1
        
                



        