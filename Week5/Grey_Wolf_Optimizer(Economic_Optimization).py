import random

print("Name : Niraj V , USN : 1BM24CS192")
def profit(x):
    return (50 * x[0] + 40 * x[1]) - (2 * x[0]**2 + 1.5 * x[1]**2 + 3 * x[0] * x[1])

wolves = [[random.uniform(0, 10), random.uniform(0, 10)] for _ in range(6)]
wolves.sort(key=profit, reverse=True)

print("Initial Wolf Pack [x1, x2]:", [[round(v, 2) for v in w] for w in wolves])
print(f"Initial Alpha (Best): {[round(v, 2) for v in wolves[0]]} | Profit: ${profit(wolves[0]):.2f}\n")

for t in range(30):
    wolves.sort(key=profit, reverse=True)
    alpha, beta, delta = wolves[0], wolves[1], wolves[2]  # Top 3 leaders
    a = 2 * (1 - t / 30)  

    for i in range(3, len(wolves)):  
        for d in range(2):
            A1, C1 = 2 * a * random.random() - a, 2 * random.random()
            A2, C2 = 2 * a * random.random() - a, 2 * random.random()
            A3, C3 = 2 * a * random.random() - a, 2 * random.random()

            X1 = alpha[d] - A1 * abs(C1 * alpha[d] - wolves[i][d])
            X2 = beta[d]  - A2 * abs(C2 * beta[d]  - wolves[i][d])
            X3 = delta[d] - A3 * abs(C3 * delta[d] - wolves[i][d])
            wolves[i][d] = max(0.0, min(10.0, (X1 + X2 + X3) / 3))

best = max(wolves, key=profit)
print(f"Optimal Production [x1, x2]: {[round(v, 2) for v in best]}")
print(f"Maximum Net Profit:          ${profit(best):.2f}")
