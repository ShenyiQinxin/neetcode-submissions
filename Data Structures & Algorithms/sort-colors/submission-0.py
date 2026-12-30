class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero, scanner, two = 0, 0, len(nums)-1
        while scanner <= two:
            if nums[scanner] == 0:
                nums[zero], nums[scanner] = nums[scanner], nums[zero]
                zero += 1
                scanner += 1
            elif nums[scanner] == 2:
                nums[scanner], nums[two] = nums[two], nums[scanner]
                two -= 1
            elif nums[scanner] == 1:
                scanner+=1

            