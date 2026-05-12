N = 4

board = [[0 for _ in range(N)] for _ in range(N)]

def is_safe(row, col):
    for i in range(col):
        if board[row][i] == 1:
            return False

    i = row
    j = col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    i = row
    j = col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True

def solve(col):
    if col >= N:
        return True

    for i in range(N):
        if is_safe(i, col):
            board[i][col] = 1

            if solve(col + 1):
                return True

            board[i][col] = 0

    return False

if solve(0):
    for row in board:
        print(row)
else:
    print("No Solution")




































# 1) N-Queens Problem
# Definition

# The N-Queens problem is a classic Constraint Satisfaction Problem (CSP) in Artificial Intelligence. 
# The objective is to place N queens on an N×N chessboard such that no two queens attack each other.

# Constraints

# A queen can attack:

#   Horizontally (same row)
#   Vertically (same column)
#   Diagonally

# So the condition is:
# No two queens should be in the same row, column, or diagonal.

# Example (4-Queens)

# Initial Board:

# _ _ _ _
# _ _ _ _
# _ _ _ _
# _ _ _ _

# Valid Solution:

# _ _ Q _
# Q _ _ _
# _ _ _ Q
# _ Q _ _

# (Q = Queen)

# Working:
#   Place first queen in first column.
#   Check if position is safe.
#   If safe, place queen.
#   Move to next column.
#   If no safe position exists, backtrack.
#   Continue until all queens are placed.

# Algorithm Used

# Backtracking Algorithm

# Backtracking tries one possible solution at a time. If a conflict occurs, it removes the previously placed queen and tries another position.

# Applications
# Chess AI problems
# Resource allocation
# Scheduling problems
# Constraint optimization

# Advantages
# Simple recursive logic
# Finds valid solution efficiently
# Good for CSP problems

# Disadvantages
# Slow for very large N
# Many recursive calls

# Conclusion

# The N-Queens problem is a constraint satisfaction problem solved using backtracking, 
# where queens are placed on a chessboard without attacking each other.