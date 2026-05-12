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



































# 4) Job Scheduling Problem
# Definition

# Job Scheduling is a greedy problem where jobs are scheduled to maximize profit before deadlines.

# Working
# Sort jobs by profit
# Select highest profit job first
# Place it before deadline
# Repeat for remaining jobs

# Example
# Job	Deadline	Profit
# J1	2	100
# J2	1	50
# J3	2	10

# Schedule:

# J2 J1

# Profit:

# 150