class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False
        
        target = total // 2
        dp = [False] * (target+1)
        # some of the number in nums sum can make target 
        dp[0] = True

        for n in nums:
            for a in range(target, n-1, -1):
                dp[a] = dp[a] or dp[a-n]

        return dp[target]

