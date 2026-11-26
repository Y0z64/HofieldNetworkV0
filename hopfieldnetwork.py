X1 = [
  [1, 1],
  [1, 0],
]

X2 = [
  [0, 0],
  [0, 1],
]

def flatten(M):
  m = []
  for row in M:
    for x in row:
      m.append(x)
  return m

def turn_bipolar(v):
  m = []
  for x in v:
    if x == 0:
      m.append(-1)
    else:
      m.append(1)
  return m

def outer_prod(a, b):
  result = []
  for ai in a:
    row = []
    for bj in b:
      row.append(ai * bj)
    result.append(row)
  return result

def train(patterns):
  n = len(patterns[0])
  T = []
  for i in range(n):
    T.append([0] * n)

  for p in patterns:
    op = outer_prod(p, p)
    for i in range(n):
      for j in range(n):
        if i != j:
          T[i][j] += op[i][j]
  return T

def F(x, prev):
  if x > 0:
    return 1
  elif x < 0:
    return -1
  return prev

def recall(T, A):
  U = A
  t = 0
  while True:
    UT = []
    for j in range(len(U)):
      s = 0
      for i in range(len(U)):
        s += U[i] * T[i][j]
      UT.append(s)

    new = []
    for j in range(len(UT)):
      new.append(F(UT[j], U[j]))

    t += 1
    print("U(" + str(t - 1) + ") * T =", UT)
    print("U(" + str(t) + ") =", new)
    if new == U:
      return U
    U = new


x1 = turn_bipolar(flatten(X1))
x2 = turn_bipolar(flatten(X2))
print("X1 =", x1)
print("X2 =", x2)

T = train([x1, x2])
print("T =")
for row in T:
  print(row)

print("\nCaso 1: A = [1, 1, 1, -1]")
print("Patron mas parecido:", recall(T, [1, 1, 1, -1]))

print("\nCaso 2: A = [-1, -1, -1, -1]")
print("Patron mas parecido:", recall(T, [-1, -1, -1, -1]))
