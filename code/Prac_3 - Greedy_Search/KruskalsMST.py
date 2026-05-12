edges = [
    (2, 'A', 'B'),
    (3, 'B', 'C'),
    (5, 'B', 'D'),
    (1, 'C', 'D')
]

edges.sort()
parent = {}

def find(node):
    if parent[node] == node:
        return node
    return find(parent[node])

def union(a, b):
    parent[find(a)] = find(b)

nodes = ['A', 'B', 'C', 'D']

for node in nodes:
    parent[node] = node

print("Kruskal MST:")

for weight, a, b in edges:
    if find(a) != find(b):
        union(a, b)
        print(a, "-", b, "=", weight)



























# 6) Kruskal’s Algorithm
# Definition

# Kruskal’s algorithm finds MST by selecting smallest edges while avoiding cycles.

# Working
# Sort all edges
# Pick smallest edge
# Check cycle
# Add if no cycle
# Repeat until MST complete

# Example

# Edges:

# A-B = 2
# B-C = 3
# C-D = 1
# A-D = 6

# Sorted:

# 1, 2, 3, 6

# Selected:

# C-D
# A-B
# B-C