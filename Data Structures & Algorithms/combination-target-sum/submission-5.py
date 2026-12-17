class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []

        def dfs(i, remain):
            if remain == 0:
                res.append(comb[:])
                return
            if i >= len(nums):
                return
            if remain < 0:
                return
            
            comb.append(nums[i])
            dfs(i, remain - nums[i])
            comb.pop()
            dfs(i+1, remain)


        dfs(0, target)

        return res
        