class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = []
        for r in range(numRows):
            row = []
            for c in range(r+1):
                prev = res[r-1] if r > 0 else []
                if c == 0 or c == r:
                    row.append(1)
                else:
                    row.append(prev[c-1]+prev[c])
            
            res.append(row)
        return res


        