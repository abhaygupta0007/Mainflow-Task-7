import itertools

def traveling_salesman(dist_matrix):
    n = len(dist_matrix)
    cities = list(range(n))
    min_path = None
    min_cost = float('inf')

    # Try all permutations except starting city fixed at 0
    for perm in itertools.permutations(cities[1:]):
        path = (0,) + perm + (0,)
        cost = sum(dist_matrix[path[i]][path[i+1]] for i in range(n))
        if cost < min_cost:
            min_cost = cost
            min_path = path
    return min_path, min_cost

# ---- Input ----
n = int(input("Enter number of cities: "))
print("Enter distance matrix row by row:")
dist_matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    dist_matrix.append(row)

path, cost = traveling_salesman(dist_matrix)
print("Shortest Path:", " -> ".join(map(str, path)))
print("Minimum Cost:", cost)
