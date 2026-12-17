class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        seen = set()

        def dfs():
            if len(seen) == len(nums):
                res.append(perm[:])
                return

            for n in nums:
                if n in seen:
                    continue

                perm.append(n)
                seen.add(n)

                dfs()
                
                seen.remove(n)
                perm.pop()


        dfs()
        return res
        