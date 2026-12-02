import random, math

print("Name : Niraj V , USN : 1BM24CS192")
routers = ["R0 (Src)", "R1", "R2", "R3", "R4 (Dst)"]
latency = [
    [0,  4,  9, 99, 99],
    [4,  0,  3,  8, 15],
    [9,  3,  0,  2, 10],
    [99, 8,  2,  0,  3],
    [99, 15, 10, 3,  0]
]
print("Routers:", routers)
print("Latency Matrix (ms):")
for row in latency: print(" ", row)

def decode_path(keys):
    mid = sorted([1, 2, 3], key=lambda x: keys[x - 1]) 
    best_p, best_c = None, float("inf")
    for k in range(len(mid) + 1): 
        path = [0] + mid[:k] + [4]
        cost = sum(latency[path[i]][path[i+1]] for i in range(len(path) - 1))
        if cost < best_c: best_p, best_c = path, cost
    return best_p, best_c

nests = [[random.random() for _ in range(3)] for _ in range(6)]
best_nest = min(nests, key=lambda n: decode_path(n)[1])
init_path, init_cost = decode_path(best_nest)

print(f"\nInitial Nests (Keys): {[[round(v, 2) for v in n] for n in nests]}")
print(f"Initial Best Route:   {' -> '.join(routers[i] for i in init_path)} | Latency: {init_cost} ms")

for _ in range(25):
    i = random.randrange(len(nests))
    step = [0.2 * (random.gauss(0, 1) / (abs(random.gauss(0, 1)) + 1e-6)) for _ in range(3)]
    cuckoo = [max(0.0, min(1.0, nests[i][d] + step[d])) for d in range(3)]
    if decode_path(cuckoo)[1] < decode_path(nests[i])[1]:
        nests[i] = cuckoo
    nests.sort(key=lambda n: decode_path(n)[1])
    for w in range(len(nests) - 2, len(nests)):
        nests[w] = [random.random() for _ in range(3)]

best_nest = min(nests, key=lambda n: decode_path(n)[1])
final_path, final_cost = decode_path(best_nest)
print(f"\nFinal Best Keys:      {[round(v, 2) for v in best_nest]}")
print(f"Optimal Route:        {' -> '.join(routers[i] for i in final_path)} | Latency: {final_cost} ms")
