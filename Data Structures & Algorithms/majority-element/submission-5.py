class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        major = None
        cnt = 0

        for n in nums:
            if cnt == 0:
                major = n
                cnt = 1
            elif major != n:
                cnt-=1
            else:
                cnt+=1

        return major
        