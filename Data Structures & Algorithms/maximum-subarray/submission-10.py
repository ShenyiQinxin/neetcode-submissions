class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        # for start in range(len(nums)):
        #     curr_sum = 0
        #     for end in range(start, len(nums)):
        #         curr_sum += nums[end]
        #         max_sum = max(max_sum, curr_sum)
        # return max_sum
        curr_sum = 0
        for n in nums:
            if curr_sum < 0:
                curr_sum = n
            else:
                curr_sum += n
            max_sum = max(max_sum, curr_sum)
        return max_sum
        