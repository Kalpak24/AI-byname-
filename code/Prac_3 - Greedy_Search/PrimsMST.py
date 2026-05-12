graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

selected = [False] * 5
selected[0] = True

print("Prim MST:")

for _ in range(4):
    minimum = 999
    x = y = 0

    for i in range(5):
        if selected[i]:
            for j in range(5):
                if not selected[j] and graph[i][j]:
                    if graph[i][j] < minimum:
                        minimum = graph[i][j]
                        x, y = i, j

    print(x, "-", y, "=", graph[x][y])
    selected[y] = True


























# 5) Prim’s Algorithm
# Definition

# Prim’s algorithm is a greedy algorithm used to find the Minimum Spanning Tree by selecting minimum edges from visited to unvisited nodes.

# Working
# Start from any vertex
# Select smallest edge
# Add connected node
# Repeat until all nodes included

# Example

# Graph:

# A---2---B
# |       /|
# 6     3  |
# |   /    |
# D---5---C

# Prim Result:

# A-B = 2
# B-C = 3
# C-D = 5