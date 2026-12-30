class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        # scanner = 0
        # res = set()
        # while scanner < len(nums):
        #     if nums[scanner] - 1 == scanner:
        #         scanner += 1
        #     elif nums[nums[scanner] - 1] == nums[scanner]:
        #         res.add(nums[scanner])
        #         scanner += 1
        #     else:
        #         home = nums[scanner] - 1
        #         nums[scanner], nums[home] = nums[home], nums[scanner]
        # return list(res)
        idx = 0
        res = []
        while idx < len(nums):
            home = nums[idx] - 1
            if nums[home] == nums[idx]:
                idx += 1
            else:
                nums[idx], nums[home] = nums[home], nums[idx]

        for i in range(len(nums)):
            if i+1 != nums[i]:
                res.append(nums[i])
        return res





            









        
        
