class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        arr = []

        for r in range(numRows):
            row = []
            for c in range(r+1):
                if c == 0 or c == r:
                    row.append(1)
                else:
                    row.append(arr[r-1][c-1] + arr[r-1][c])

            arr.append(row)

        return arr



        