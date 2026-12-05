class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2
        dp = [False] * (target+1) # for n, could this amount to be make w/o n
        dp[0] = True # dp[1]


        for n in nums:
            for a in range(target, n-1, -1): 
                dp[a] = dp[a] or dp[a-n] # could we make a by with n or without n 

        return dp[-1]
        