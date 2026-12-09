class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        arr = []

        for r in range(numRows): # 0  1   2   3 4 
            row = []
            for c in range(r+1): # 0  01  012
                if c == 0 or c == r:
                    row.append(1)
                else:
                    val = arr[r-1][c-1] + arr[r-1][c]
                    row.append(val)
            arr.append(row)
        return arr
                


        