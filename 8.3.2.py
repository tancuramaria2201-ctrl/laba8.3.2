import math

print("8.3.2 a)")
# Обчислення елемента послідовності

x = float(input("Введіть x: "))
k = int(input("Введіть k: "))

xk = ((-1) ** k * x ** k) / k

print("xk =", xk)

print("\n8.3.2 b)")
# Обчислення добутку

n = int(input("Введіть n: "))

P = 1

for i in range(1, n + 1):
    P = P * ((i + 1) / (i + 2))

print("P =", P)

print("\n8.3.2 c)")
# Обчислення визначника

x = float(input("Введіть x для матриці: "))
n = int(input("Введіть порядок матриці n: "))

A = []

for i in range(n):
    row = []

    for j in range(n):
        if i == j:
            row.append(1 + x ** 2)
        elif abs(i - j) == 1:
            row.append(x)
        else:
            row.append(0)

    A.append(row)

print("Матриця:")

for row in A:
    print(row)

# Формула визначника для такої матриці
d0 = 1
d1 = 1 + x ** 2

if n == 1:
    det = d1
else:
    for i in range(2, n + 1):
        d = (1 + x ** 2) * d1 - x ** 2 * d0
        d0 = d1
        d1 = d

    det = d1

print("Визначник =", det)

print("\n8.3.2 d)")
# Обчислення суми

x = float(input("Введіть x для суми: "))
n = int(input("Введіть n: "))

a1 = 1
a2 = 1

S = x / a1 + x ** 2 / a2

a_prev2 = a1
a_prev1 = a2

for k in range(3, n + 1):
    ak = (k - 1) / k + a_prev2

    S = S + x ** k / ak

    a_prev2 = a_prev1
    a_prev1 = ak

print("S =", S)

print("\n8.3.2 e)")
# Обчислення ch(x) через ряд Тейлора

x = float(input("Введіть x для ch(x): "))
e = float(input("Введіть точність e: "))

s = 1
term = 1
k = 1

while abs(term) > e:
    term = term * x ** 2 / ((2 * k - 1) * (2 * k))
    s = s + term
    k += 1

print("Результат через ряд Тейлора:", s)

y = math.cosh(x)

print("Значення math.cosh(x):", y)

print("Різниця:", abs(s - y))