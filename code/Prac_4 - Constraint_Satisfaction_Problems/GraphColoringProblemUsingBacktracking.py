graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m = 3
n = 4
color = [0] * n

def is_safe(node, c):
    for i in range(n):
        if graph[node][i] == 1 and color[i] == c:
            return False
    return True

def solve(node):
    if node == n:
        return True

    for c in range(1, m + 1):
        if is_safe(node, c):
            color[node] = c

            if solve(node + 1):
                return True

            color[node] = 0

    return False

if solve(0):
    print("Color Assignment:", color)
else:
    print("No Solution")






































# 2) Graph Coloring Problem
# Definition

# Graph Coloring is a Constraint Satisfaction Problem where colors are assigned to graph vertices 
# such that no two adjacent vertices have the same color.

# Constraint

# If two vertices are directly connected by an edge, they must have different colors.

# Example

# Graph:

# A ----- B
# |     / |
# |   /   |
# C ----- D

# Color Assignment:

# A = Red
# B = Blue
# C = Green
# D = Blue

# Valid because adjacent vertices have different colors.

# Working
#   Start with first vertex.
#   Assign a color.
#   Check if adjacent vertex has same color.
#   If conflict occurs, try another color.
#   Move to next vertex.
#   Repeat until all vertices are colored.

# Algorithm Used

# Backtracking Algorithm

# The algorithm tries assigning colors recursively. If a color violates constraints, it backtracks and tries another color.

# Applications
# Map coloring
# Timetable scheduling
# Register allocation in compilers
# Frequency assignment in networks

# Advantages
# Efficient for small graphs
# Easy implementation
# Solves CSP effectively

# Disadvantages
# Time complexity increases with graph size
# More colors may increase computation

# Conclusion

# Graph Coloring is a constraint satisfaction problem solved using backtracking, where vertices are colored 
# without assigning the same color to adjacent nodes.