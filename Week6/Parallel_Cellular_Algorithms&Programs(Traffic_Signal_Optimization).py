
print("Name : Niraj V , USN : 1BM24CS192")
grid = [
    {"green": 12, "cars": 55},  # Intersection 0: High queue, short light
    {"green": 50, "cars": 6},   # Intersection 1: Low queue, overly long light
    {"green": 15, "cars": 42},  # Intersection 2: High queue, short light
    {"green": 45, "cars": 10}   # Intersection 3: Low queue, long light
]

def show_state(step, g):
    details = " | ".join(f"I{i}: {c['green']:2d}s ({c['cars']:2d} cars)" for i, c in enumerate(g))
    print(f"Step {step:2d} -> {details} || Total Queue: {sum(c['cars'] for c in g)}")

print("Initial Traffic Grid:")
show_state(0, grid)
print("-" * 82)


for step in range(1, 26):
    next_grid = []
    for i in range(len(grid)):
        neighbors = [grid[(i - 1) % 4], grid[i], grid[(i + 1) % 4]]
        avg_green = sum(n["green"] for n in neighbors) / 3
        
        pressure = (grid[i]["cars"] - 15) * 0.4
        new_green = max(10, min(60, round(0.5 * grid[i]["green"] + 0.5 * avg_green + pressure)))
        
        cleared = round(new_green * 0.6)
        new_cars = max(0, grid[i]["cars"] + 12 - cleared)
        next_grid.append({"green": new_green, "cars": new_cars})
    
    grid = next_grid
    if step in (1, 2, 3, 4, 5, 6):
        show_state(step, grid)
