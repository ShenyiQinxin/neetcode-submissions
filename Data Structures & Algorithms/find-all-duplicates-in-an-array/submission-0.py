class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        scanner = 0
        res = set()
        while scanner < len(nums):
            if nums[scanner] - 1 == scanner:
                scanner += 1
            elif nums[nums[scanner] - 1] == nums[scanner]:
                res.add(nums[scanner])
                scanner += 1
            else:
                home = nums[scanner] - 1
                nums[scanner], nums[home] = nums[home], nums[scanner]
        return list(res)




        
        
