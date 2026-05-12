# BFS for Undirected Graph

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = []
queue = []

def bfs(start):
    visited.append(start)
    queue.append(start)

    while queue:
        vertex = queue.pop(0)
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

print("BFS Traversal:")
bfs('A')



















































# Breadth First Search (BFS)
# Definition

# Breadth First Search (BFS) is a graph traversal algorithm used to visit all vertices of a graph level by level. 
# It starts from a source node and explores all neighboring nodes first before moving to the next level.

# Working Principle
#   BFS uses a Queue (FIFO) data structure.
#   Start from the source vertex.
#   Mark it as visited.
#   Add it to the queue.
#   Remove one vertex from queue.
#   Visit all its unvisited neighbors.
#   Add neighbors to queue.
#   Repeat until queue becomes empty.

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


# BFS Traversal

# Starting from A

# Step 1:

# Visit A
# Queue = [A]

# Step 2:

# Remove A
# Visit B, C
# Queue = [B, C]

# Step 3:

# Remove B
# Visit D, E
# Queue = [C, D, E]

# Step 4:

# Remove C
# Visit F
# Queue = [D, E, F]

# Final Traversal:

# A B C D E F