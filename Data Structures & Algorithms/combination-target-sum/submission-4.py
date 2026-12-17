class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []

        def dfs(i, rem):
            if rem == 0:
                res.append(comb[:])
                return
            if rem < 0:
                return
            if i >= len(nums):
                return
            
            comb.append(nums[i])
            dfs(i, rem-nums[i])
            comb.pop()
            dfs(i+1, rem)



        dfs(0, target)

        return res

