graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

dist = {node: 999 for node in graph}
dist['A'] = 0
visited = []

while len(visited) < len(graph):
    min_node = None
    for node in graph:
        if node not in visited:
            if min_node is None or dist[node] < dist[min_node]:
                min_node = node

    visited.append(min_node)

    for neighbor in graph[min_node]:
        new_dist = dist[min_node] + graph[min_node][neighbor]
        if new_dist < dist[neighbor]:
            dist[neighbor] = new_dist

print(dist)


























# 3) Single Source Shortest Path Problem
# Definition

# It finds the shortest path from one source node to all other nodes in a weighted graph.

# Working
# Start from source node
# Assign 0 distance to source
# Assign infinity to others
# Pick nearest node
# Update neighboring distances
# Repeat until all nodes visited

# Example
# A --1-- B
# |      / |
# 4    2   5
# |  /     |
# C --1-- D

# From A:

# A = 0
# B = 1
# C = 3
# D = 4