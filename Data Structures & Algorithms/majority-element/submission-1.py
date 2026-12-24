class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = 0
        cnt = 0
        for n in nums:
            if cnt == 0:
                majority = n

            if n == majority:
                cnt += 1
            else:
                cnt -= 1

        return majority