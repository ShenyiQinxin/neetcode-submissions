class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2
        dp = [False] * (target+1) # could the amount a be make with or without n 
        dp[0] = True

        for n in nums:
            for a in range(target, n-1, -1): # dry run going from 1 ... target
                dp[a] = dp[a] or dp[a-n]

        return dp[-1]
        