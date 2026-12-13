class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # max_sum = float('-inf')
        # for start in range(len(nums)):
        #     sub_sum = nums[start]
        #     for end in range(start+1, len(nums)):
        #         sub_sum += nums[end]

        #     max_sum = max(max_sum, sub_sum)
        # return max_sum
        max_sum = float('-inf')
        curr_sum = 0
        for n in nums:
            if curr_sum < 0:
                curr_sum = n 
            else:
                curr_sum += n
            max_sum = max(max_sum, curr_sum)
        return max_sum

                
                
        