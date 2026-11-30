import random

# 1. Problem Setup: Recover clean signal from noisy signal using an optimal filter weight
clean_signal = [10, 20, 30, 40, 50]
noisy_signal = [12, 18, 33, 38, 52]
print("Clean Target: ", clean_signal)
print("Noisy Input:  ", noisy_signal)

# Objective: Minimize Mean Squared Error (MSE) by finding best scaling/filter weight w
def loss(w):
    filtered = [round(x * w, 2) for x in noisy_signal]
    return sum((c - f) ** 2 for c, f in zip(clean_signal, filtered)) / len(clean_signal)

# 2. Initialize Swarm (8 particles with random positions & velocities)
pos = [random.uniform(0.5, 1.5) for _ in range(8)]
vel = [0.0] * 8
pbest = pos[:]
gbest = min(pbest, key=loss)

print(f"\nInitial Particles: {[round(p, 3) for p in pos]}")
print(f"Initial Best Weight: {gbest:.3f} | Initial MSE Loss: {loss(gbest):.3f}")

# 3. PSO Optimization Loop (30 iterations)
for _ in range(30):
    for i in range(len(pos)):
        r1, r2 = random.random(), random.random()
        vel[i] = 0.5 * vel[i] + 1.5 * r1 * (pbest[i] - pos[i]) + 1.5 * r2 * (gbest - pos[i])
        pos[i] += vel[i]
        if loss(pos[i]) < loss(pbest[i]): pbest[i] = pos[i]
    gbest = min(pbest, key=loss)

# 4. Final Output
recovered = [round(x * gbest, 2) for x in noisy_signal]
print(f"\nOptimal Filter Weight: {gbest:.4f}")
print(f"Final MSE Loss:        {loss(gbest):.4f}")
print(f"Recovered Signal:      {recovered}")
