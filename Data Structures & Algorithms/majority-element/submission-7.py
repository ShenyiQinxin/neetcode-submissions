class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        major = None
        cnt = 0

        for n in nums:
            if major == n:
                cnt += 1
            elif cnt == 0:
                major = n
                cnt += 1
            elif major != n:
                cnt -= 1
        return major



        