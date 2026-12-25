class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        m, cnt = None, 0

        for n in nums:
            if m == n:
                cnt += 1
            elif cnt == 0:
                m = n
                cnt += 1
            elif m != n:
                cnt -= 1

        return m

        