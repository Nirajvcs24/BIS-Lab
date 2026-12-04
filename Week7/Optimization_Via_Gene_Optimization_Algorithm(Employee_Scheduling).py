import random

print("Name : Niraj V , USN : 1BM24CS192")
E, S, need = 5, 7, 2  # employees, shifts, required per shift
fit = lambda g: -sum(abs(sum(g[e][s] for e in range(E)) - need) for s in range(S)) - sum(
    abs(sum(g[e]) - (E * need / E)) for e in range(E)
)
pop = [[[random.randint(0, 1) for _ in range(S)] for _ in range(E)] for _ in range(40)]

for _ in range(200):
  pop.sort(key=fit, reverse=True)
  pop = pop[:10] + [
      [
          [
              (
                  1 - c
                  if random.random() < 0.05
                  else (a if random.random() < 0.5 else b)
              )
              for a, b, c in zip(p1[e], p2[e], ch[e])
          ]
          for e in range(E)
      ]
      for _ in range(30)
      for p1, p2, ch in [(pop[0], random.choice(pop[:10]), random.choice(pop))]
  ]

for e, row in enumerate(max(pop, key=fit)):
  print(f"Emp {e}: {row}")
