class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []
        comb = []

        def dfs(i, total):
            if total == target:
                res.append(comb[:])
                return
            if total > target:
                return
            if i >= len(candidates):
                return
            
            comb.append(candidates[i])
            dfs(i+1, total+candidates[i])
            comb.pop()
            while i < len(candidates)-1 and candidates[i] == candidates[i+1]:
                i+=1
            dfs(i+1, total)


         

        dfs(0, 0)
        return res
        