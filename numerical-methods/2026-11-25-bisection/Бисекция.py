def bisection(f, a, b, eps=1e-10, max_iter=200):
    if f(a) * f(b) > 0:
        raise ValueError("На концах нужен разный знак")
    for x in (a, b):
        if f(x) == 0:
            return x, []
    history = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        y = f(c)
        history.append((k, a, b, c, y, b-a))
        if y == 0 or (b-a <= eps and abs(y) <= eps):
            return c, history
        if f(a) * y < 0:
            b = c
        else:
            a = c
    raise RuntimeError("Превышено число итераций")

from math import exp, ceil, log2
from pathlib import Path
import matplotlib.pyplot as plt

f = lambda x: x**3 - 2*x - 5
print("1. f(2), f(3):", f(2), f(3))
root, journal = bisection(f, 2, 3, 1e-6)
print("k | a | b | c | f(c) | b-a")
for row in journal:
    print(" | ".join(f"{v:.10g}" for v in row))
print("Корень, невязка:", root, abs(f(root)))
print("Первый интервал уже 1e-6:", next(row[0] for row in journal if row[-1] < 1e-6))
print("После 20 делений начальный интервал стал короче 1e-6. Это строка 21, потому что строка 1 описывает начальный интервал.")

g = lambda x: x**3 - 4*x
for j in range(-6, 7):
    print("x, g(x):", j/2, g(j/2))
print("Интервал | численно | аналитически | ошибка | итерации")
for exact in (-2, 0, 2):
    a, b = exact-0.5, exact+0.5
    x, h = bisection(g, a, b, 1e-8)
    print((a,b), x, exact, abs(x-exact), len(h))
print("На симметричных интервалах корень лежит в середине, поэтому хватает одного шага.")
print("На всём интервале найден только", bisection(g, -3, 3)[0])

g = lambda x: exp(x)-3*x
print("f(0), f(1):", g(0), g(1))
epsilons = [10.0**(-k) for k in (2,4,6,8,10)]
counts = []
print("eps | вычислений середины | делений | длина | невязка | теоретически делений")
for eps in epsilons:
    root, h = bisection(g, 0, 1, eps)
    counts.append(len(h)-1)
    print(eps, len(h), len(h)-1, h[-1][-1], abs(g(root)), ceil(log2(1/eps)))
plt.semilogx(epsilons, counts, "o-")
plt.xlabel("Допуск ε")
plt.ylabel("Число делений")
plt.grid(True)
plt.tight_layout()
plt.savefig(Path(__file__).with_name("Точность.png"))
print("Уменьшение допуска в 100 раз требует примерно log2(100) = 6.64 дополнительных делений. Для непрерывной функции смена знака сохраняет корень в скобке, ширина которой уменьшается вдвое за шаг.")
