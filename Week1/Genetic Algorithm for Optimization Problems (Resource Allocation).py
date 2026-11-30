import random

# Problem: Maximize value within capacity = 10
items = [(6, 30), (3, 14), (4, 16), (2, 9)]  # (weight/resource, value)
CAP = 10

print(f"Capacity: {CAP} | Items (Weight, Value): {items}")

def fitness(ind):
    w = sum(items[i][0] for i, bit in enumerate(ind) if bit)
    v = sum(items[i][1] for i, bit in enumerate(ind) if bit)
    return v if w <= CAP else 0

# Initialize population
pop = [[random.randint(0, 1) for _ in items] for _ in range(20)]

# Evolve for 50 generations
for _ in range(50):
    pop.sort(key=fitness, reverse=True)
    next_gen = pop[:4]
    while len(next_gen) < 20:
        p1, p2 = random.sample(pop[:10], 2)
        cut = random.randint(1, len(items) - 1)
        child = p1[:cut] + p2[cut:]
        if random.random() < 0.2:
            idx = random.randrange(len(items))
            child[idx] ^= 1
        next_gen.append(child)
    pop = next_gen

best = max(pop, key=fitness)
chosen = [items[i] for i, bit in enumerate(best) if bit]
print(f"Best Mask: {best} | Chosen Items: {chosen} | Total Value: {fitness(best)}")
