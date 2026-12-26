class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict

        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                if val in rows[r] or val in cols[c] or val in boxes[(r//3, c//3)]:                    # 1. when is it invalid?
                    return False
                rows[r].add(val)
                cols[c].add(val)                       # 2. add to cols
                boxes[(r//3, c//3)].add(val)         # 3. add to boxes
        return True