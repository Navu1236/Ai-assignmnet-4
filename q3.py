def is_valid_sudoku(board, row, col, num):
    """
    Checks the CSP constraints for Sudoku:
    No duplicates in the row, column, or 3x3 subgrid.
    """
    for i in range(9):
        if board[row][i] == num:
            return False
            
    for i in range(9):
        if board[i][col] == num:
            return False
            
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
                
    return True

def solve_sudoku(board):
    """
    Uses Backtracking to fill the empty cells (represented by 0).
    """
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0: 
                for num in range(1, 10): 
                    if is_valid_sudoku(board, row, col, num):
                        board[row][col] = num # Assign the number
                        
                        if solve_sudoku(board):
                            return True 
                            
                        board[row][col] = 0
                        
                return False 
    
    return True 
sudoku_board = [
    [0, 0, 3, 0, 2, 0, 6, 0, 0], # Row A
    [9, 0, 0, 3, 0, 5, 0, 0, 1], # Row B
    [0, 0, 1, 8, 0, 6, 4, 0, 0], # Row C
    [0, 0, 8, 1, 0, 2, 9, 0, 0], # Row D
    [7, 0, 0, 0, 0, 0, 0, 0, 8], # Row E
    [0, 0, 6, 7, 0, 8, 2, 0, 0], # Row F
    [0, 0, 2, 6, 0, 9, 5, 0, 0], # Row G
    [8, 0, 0, 2, 0, 3, 0, 0, 9], # Row H
    [0, 0, 5, 0, 1, 0, 3, 0, 0]  # Row I
]

print("Solving Sudoku using CSP Backtracking...\n")

if solve_sudoku(sudoku_board):
    print("Solution Found:")
    print("-" * 25)
    for row in sudoku_board:
        print(" ".join(str(num) for num in row))
    print("-" * 25)
else:
    print("No solution exists for this puzzle.")