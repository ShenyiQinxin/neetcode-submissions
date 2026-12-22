class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = []
        cols, diag, antiDiag = set(), set(), set()

        def dfs(r):
            if r == n:
                res.append(board[:])
                return

            for c in range(n):
                if c in cols or r-c in diag or r+c in antiDiag:
                    continue
                board.append('.'*c + 'Q' + '.'*(n-c-1))
                cols.add(c)
                diag.add(r-c)
                antiDiag.add(r+c)

                dfs(r+1)

                board.pop()
                cols.remove(c)
                diag.remove(r-c)
                antiDiag.remove(r+c)


          

        dfs(0)
        return res

    
        