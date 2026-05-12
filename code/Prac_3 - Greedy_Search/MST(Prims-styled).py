graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

selected = [False] * 5
selected[0] = True

print("Edges in MST:")

for _ in range(4):
    minimum = 999
    x = y = 0

    for i in range(5):
        if selected[i]:
            for j in range(5):
                if not selected[j] and graph[i][j]:
                    if minimum > graph[i][j]:
                        minimum = graph[i][j]
                        x, y = i, j

    print(x, "-", y, "=", graph[x][y])
    selected[y] = True



























# 2) Minimum Spanning Tree (MST)
# Definition

# Minimum Spanning Tree is a subset of a weighted graph that connects all vertices with minimum total edge weight without forming cycles.

# Properties
# Connects all vertices
# No cycles
# Minimum total cost
# Contains (V−1) edges
# Example

# Graph:

# A---2---B
# |       /|
# 6     3  |
# |   /    |
# D---5---C

# MST:

# A-B = 2
# B-C = 3
# C-D = 5

# Total Cost = 10