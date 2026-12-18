class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row, col, square = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
        n = len(board)
        for i in range(n):
            for j in range(n):
                element = board[i][j]
                if element == '.':
                    continue
                if element in row[i] or element in col[j] or element in square[(i//3, j//3)]:
                    return False
                row[i].add(element)
                col[j].add(element)
                square[(i//3, j//3)].add(element)
        return True
                