class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # cnt = 0
        # for start in range(len(nums)):
        #     run_sum = 0
        #     for end in range(start, len(nums)):
        #         run_sum += nums[end]
        #         if run_sum == k:
        #             cnt += 1
        # return cnt

        map1 = {0: 1}
        prefix = 0
        cnt = 0
        for n in nums:
            prefix += n
            if prefix - k in map1:
                cnt += map1[prefix-k]
            map1[prefix] = map1.get(prefix, 0) + 1
        return cnt



        
        