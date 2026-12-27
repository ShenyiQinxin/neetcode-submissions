class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_sets, col_sets, box_sets = defaultdict(set), defaultdict(set), defaultdict(set)
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                box_idx = r//3 * 3 + c//3
                n = board[r][c]
                if n == '.':
                    continue
                if n in row_sets[r] or n in col_sets[c] or n in box_sets[box_idx]:
                    return False
                row_sets[r].add(n)
                col_sets[c].add(n)
                box_sets[box_idx].add(n)
        return True

        