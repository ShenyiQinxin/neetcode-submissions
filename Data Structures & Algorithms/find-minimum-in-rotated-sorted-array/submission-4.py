class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        while l < r: # when the pointers converge, we have the answer
            mid = (l+r)//2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid # mid could be the smallest
        return nums[l] # l==r

        

        
        