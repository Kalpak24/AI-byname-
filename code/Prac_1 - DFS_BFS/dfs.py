# DFS for Undirected Graph

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = set()

def dfs(vertex):
    if vertex not in visited:
        print(vertex, end=" ")
        visited.add(vertex)

        for neighbour in graph[vertex]:
            dfs(neighbour)

start = 'A'
print("DFS Traversal:")
dfs(start)














































# Depth First Search (DFS)
# Definition

# Depth First Search (DFS) is a graph traversal algorithm used to visit all vertices of a graph by 
# exploring one branch completely before moving to another branch. It follows the depth-first approach.

# Working Principle
#   DFS starts from a source node.
#   Mark the node as visited.
#   Visit one unvisited neighbor.
#   Continue visiting deeper nodes recursively.
#   If no unvisited neighbor exists, backtrack.
#   Repeat until all vertices are visited.

# DFS uses:

# Recursion or Stack

# Example Graph
#       A
#      / \
#     B   C
#    / \   \
#   D   E   F

# Graph representation:

# A → B, C
# B → A, D, E
# C → A, F
# D → B
# E → B, F
# F → C, E

# DFS Traversal

# Starting from A

# Step 1:

# Visit A

# Step 2:

# Go to B

# Step 3:

# Go to D

# D has no unvisited neighbor:

# Backtrack to B

# Step 4:

# Go to E

# Step 5:

# Go to F

# Step 6:

# Go to C

# Final Traversal:

# A B D E F C