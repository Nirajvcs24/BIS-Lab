import random

# 1. Problem Setup: Distance matrix between Water Junctions (0=Reservoir, 1..3=Valves)
junctions = ["Reservoir", "Valve A", "Valve B", "Valve C"]
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
n = len(dist)
pheromone = [[1.0] * n for _ in range(n)]

print("Junctions:", junctions)
print("Distance Matrix (km):")
for row in dist: print(" ", row)
print("Initial Pheromone Level: 1.0 on all pipes\n")

# 2. ACO Loop (20 iterations, 5 ants per iteration)
best_route, best_len = None, float("inf")

for _ in range(20):
    routes = []
    for _ in range(5):
        tour = [0]  # Start at Reservoir
        while len(tour) < n:
            curr = tour[-1]
            unvisited = [j for j in range(n) if j not in tour]
            # Probability weighted by pheromone / distance^2
            weights = [pheromone[curr][j] / (dist[curr][j] ** 2) for j in unvisited]
            tour.append(random.choices(unvisited, weights=weights)[0])
        tour.append(0)  # Return to Reservoir
        length = sum(dist[tour[i]][tour[i+1]] for i in range(n))
        routes.append((tour, length))
        if length < best_len: best_route, best_len = tour, length

    # Evaporate & Deposit Pheromones
    pheromone = [[p * 0.5 for p in row] for row in pheromone]
    for tour, length in routes:
        for i in range(n):
            pheromone[tour[i]][tour[i+1]] += 10.0 / length

# 3. Final Output
named_route = " -> ".join(junctions[i] for i in best_route)
print(f"Optimal Water Route: {named_route}")
print(f"Total Pipeline Distance: {best_len} km")
