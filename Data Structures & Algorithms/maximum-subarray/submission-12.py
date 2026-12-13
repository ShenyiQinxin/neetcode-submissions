class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        # for i in range(len(nums)): #n^2 1
        #     curr_sum = 0
        #     for j in range(i, len(nums)):
        #         curr_sum += nums[j]
        #         max_sum = max(max_sum, curr_sum)
        curr_sum = 0
        for n in nums:
            if curr_sum < 0:
                curr_sum = n
            else:
                curr_sum += n
            max_sum = max(max_sum, curr_sum)


        return max_sum
        