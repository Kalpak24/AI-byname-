graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'A': 2, 'C': 1, 'D': 7},
    'C': {'A': 4, 'B': 1, 'D': 3},
    'D': {'B': 7, 'C': 3}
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
        if dist[min_node] + graph[min_node][neighbor] < dist[neighbor]:
            dist[neighbor] = dist[min_node] + graph[min_node][neighbor]

print(dist)



































# 7) Dijkstra’s Algorithm
# Definition

# Dijkstra’s algorithm finds shortest path from one source node to all other nodes using greedy approach.

# Formula
# New Distance = Current Distance + Edge Weight
# Working
# Set source = 0
# Others = infinity
# Pick minimum distance node
# Update neighbors
# Repeat

# Example
# A --2-- B
# |      / |
# 4    1   7
# |  /     |
# C --3-- D

# Shortest from A:

# A = 0
# B = 2
# C = 3
# D = 6