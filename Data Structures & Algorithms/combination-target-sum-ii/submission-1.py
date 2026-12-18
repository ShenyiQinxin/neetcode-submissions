class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []
        candidates.sort()

        def dfs(i, total):
            if total == target:
                res.append(comb[:])
                return
            if total > target:
                return
            if i >= len(candidates):
                return
            
            comb.append(candidates[i])
            dfs(i+1, candidates[i]+total)
            comb.pop()
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            dfs(i+1, total)


        dfs(0, 0)
        return res

        