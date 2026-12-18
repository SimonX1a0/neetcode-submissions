class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row, col, square = {}, {}, {}
        n = len(board)
        for i in range(n):
            for j in range(n):
                element = board[i][j]
                #print(element)
                if element == '.':
                    continue
                r = row.get(i, set())
                c = col.get(j, set())
                s = square.get((i//3,j//3), set())
                #print(r, c, s)
                if element in r or element in c or element in s:
                    return False
                r.add(element)
                c.add(element)
                s.add(element)
                row[i] = r
                col[j] = c
                square[(i//3, j//3)] = s
        return True
                