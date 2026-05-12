import heapq

# Goal state
goal = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]]

# Heuristic function (Misplaced Tiles)
def heuristic(state):
    count = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1
    return count

# Find empty tile position
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Generate possible moves
def get_neighbors(state):
    neighbors = []
    x, y = find_blank(state)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(new_state)

    return neighbors

# A* Algorithm
def astar(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))
    visited = []

    while pq:
        f, g, current = heapq.heappop(pq)

        if current == goal:
            print("Goal Reached!")
            for row in current:
                print(row)
            return

        visited.append(current)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                heapq.heappush(pq, (g + 1 + heuristic(neighbor), g + 1, neighbor))

# Initial state
start = [[1, 2, 3],
         [4, 0, 6],
         [7, 5, 8]]

astar(start)









































# A* Algorithm for 8-Puzzle Problem
# Definition

# A* (A-Star) is a search algorithm used to find the shortest path or optimal solution in search problems. 
# It combines the actual cost from the start node and the estimated cost to the goal node using a heuristic function.

# Formula:

#   f(n) = g(n) + h(n)

# Where:

#   g(n) = cost from start node to current node
#   h(n) = estimated cost to goal (heuristic)
#   f(n) = total cost

# 8-Puzzle Problem

# The 8-puzzle consists of:

#   8 numbered tiles
#   1 blank space
#   3×3 board

# Goal: Arrange tiles in correct order.

# Goal State:

# 1 2 3
# 4 5 6
# 7 8 _

# Initial State:

# 1 2 3
# 4 _ 6
# 7 5 8

# Working Principle
#   Start with initial state.
#   Calculate heuristic value.
#   Generate possible moves.
#   Select state with minimum total cost.
#   Continue until goal state is reached.

# A* uses:

# Priority Queue + Heuristic Search












# import heapq   # Import priority queue library

# # Goal state
# goal = [[1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 0]]   # 0 represents blank space


# # Heuristic function (Counts misplaced tiles)
# def heuristic(state):
#     count = 0

#     # Check each tile
#     for i in range(3):
#         for j in range(3):

#             # Ignore blank tile and count wrong positions
#             if state[i][j] != 0 and state[i][j] != goal[i][j]:
#                 count += 1

#     return count


# # Function to find blank tile position
# def find_blank(state):

#     # Search entire board
#     for i in range(3):
#         for j in range(3):

#             # Return position of blank tile
#             if state[i][j] == 0:
#                 return i, j


# # Function to generate possible moves
# def get_neighbors(state):
#     neighbors = []

#     # Get blank tile position
#     x, y = find_blank(state)

#     # Possible moves: Up, Down, Left, Right
#     moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

#     for dx, dy in moves:
#         nx = x + dx
#         ny = y + dy

#         # Check board boundaries
#         if 0 <= nx < 3 and 0 <= ny < 3:

#             # Copy current state
#             new_state = [row[:] for row in state]

#             # Swap blank tile with neighbor
#             new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]

#             # Store new state
#             neighbors.append(new_state)

#     return neighbors


# # A* Algorithm
# def astar(start):

#     # Priority queue
#     pq = []

#     # Add initial state with heuristic value
#     heapq.heappush(pq, (heuristic(start), 0, start))

#     # Store visited states
#     visited = []

#     while pq:

#         # Get state with lowest cost
#         f, g, current = heapq.heappop(pq)

#         # Check goal state
#         if current == goal:
#             print("Goal Reached!")

#             # Print final board
#             for row in current:
#                 print(row)

#             return

#         # Mark current state as visited
#         visited.append(current)

#         # Generate next possible states
#         for neighbor in get_neighbors(current):

#             # Avoid revisiting states
#             if neighbor not in visited:

#                 # f(n) = g(n) + h(n)
#                 heapq.heappush(
#                     pq,
#                     (g + 1 + heuristic(neighbor), g + 1, neighbor)
#                 )


# # Initial puzzle state
# start = [[1, 2, 3],
#          [4, 0, 6],
#          [7, 5, 8]]

# # Start A* search
# astar(start)