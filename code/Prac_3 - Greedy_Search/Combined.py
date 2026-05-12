# 1. Selection Sort
def selection_sort():
    arr = [64, 25, 12, 22, 11]

    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    print("Selection Sort:", arr)


# 2. Minimum Spanning Tree
def minimum_spanning_tree():
    graph = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]

    selected = [False] * 5
    selected[0] = True

    print("Minimum Spanning Tree:")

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


# 3. Single Source Shortest Path
def single_source_shortest_path():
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

    print("Shortest Path:", dist)


# 4. Job Scheduling
def job_scheduling():
    jobs = [('J1', 2, 100), ('J2', 1, 50), ('J3', 2, 10), ('J4', 1, 20)]

    jobs.sort(key=lambda x: x[2], reverse=True)

    slots = [False] * 3
    result = []

    for job in jobs:
        for j in range(job[1] - 1, -1, -1):
            if not slots[j]:
                slots[j] = True
                result.append(job[0])
                break

    print("Scheduled Jobs:", result)


# 5. Prim's MST
def prim_mst():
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


# 6. Kruskal MST
def kruskal_mst():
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


# 7. Dijkstra
def dijkstra():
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

    print("Dijkstra:", dist)


# Function Calls
selection_sort()
minimum_spanning_tree()
single_source_shortest_path()
job_scheduling()
prim_mst()
kruskal_mst()
dijkstra()









































# Greedy Algorithm is an algorithmic technique in which the best possible solution is chosen at each step without considering future consequences. 
# It works on the principle of making locally optimal choices to achieve a globally optimal solution.


# 1) Selection Sort

# Selection Sort repeatedly selects the smallest element from the unsorted part of the array and places it at the correct position. 
# It is simple and easy to implement but less efficient for large datasets.

# Example:

# 64 25 12 22 11
# ↓
# 11 12 22 25 64

# 2) Minimum Spanning Tree (MST)

# A Minimum Spanning Tree is a subset of a weighted graph that connects all vertices with minimum total edge cost without forming cycles. 
# It is useful in network design problems.

# Properties:

# Connects all vertices
# No cycles
# Contains V−1 edges

# Example:
# A---2---B
# |       /|
# 6     3  |
# |   /    |
# D---5---C
# MST:
# A-B = 2
# B-C = 3
# C-D = 5

# 3) Single Source Shortest Path Problem

# This problem finds the shortest path from one source vertex to all other vertices in a graph. 
# It is widely used in navigation and routing systems.

# Example:

# Source A
# A → B = 1
# A → C = 3
# A → D = 4
#
# 4) Job Scheduling Problem

# Job Scheduling is used to maximize profit by scheduling jobs within their deadlines. Jobs with higher profit are selected first.

# Example:

# J1 = Profit 100
# J2 = Profit 50
# Schedule: J2, J1

# 5) Prim’s Algorithm

# Prim’s Algorithm is a greedy method to find MST by starting from one vertex and repeatedly adding the minimum edge 
# connecting visited and unvisited nodes.

# Applications:

# Cable networks
# Road construction
# LAN setup

# 6) Kruskal’s Algorithm

# Kruskal’s Algorithm finds MST by sorting all edges and selecting the smallest edge that does not create a cycle.

# Steps:

# Sort edges
# Pick minimum edge
# Avoid cycles
# Repeat

# 7) Dijkstra’s Algorithm

# Dijkstra’s Algorithm finds the shortest path from one source node to all other nodes in a weighted graph with non-negative edge weights.

# Formula:

# Shortest Distance = Current Distance + Edge Weight

# Applications:

# GPS navigation
# Internet routing
# Robot movement