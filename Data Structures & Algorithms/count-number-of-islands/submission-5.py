class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        cnt = 0

        def sink(r, c):
            if (r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == '0'):
                return
            grid[r][c] = '0' # sink this land
            sink(r-1, c)
            sink(r, c-1)
            sink(r, c+1)
            sink(r+1, c)




        for r in range(rows): # m*n m*n
            for c in range(cols):
                if grid[r][c] == '1':
                    sink(r, c) # wont count the same island again
                    cnt +=1
        return cnt
        