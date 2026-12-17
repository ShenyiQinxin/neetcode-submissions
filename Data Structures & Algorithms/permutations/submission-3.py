class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        seen = set()

        def dfs():
            if len(nums) == len(perm):
                res.append(perm[:])
                return

            for n in nums:
                if n in seen:
                    continue

                perm.append(n)
                seen.add(n)

                dfs()

                perm.pop()
                seen.remove(n)
            

        dfs()

        return res
        