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

import math
from pathlib import Path
import matplotlib.pyplot as plt

def newton(f, df, x, eps):
    history = []
    for _ in range(80):
        if df(x) == 0:
            return None, history
        y = x - f(x)/df(x)
        history.append((x, df(x), y-x, y))
        if abs(f(y)) <= eps and abs(y-x) <= eps:
            return y, history
        if any(y == row[0] for row in history):
            return None, history
        x = y
    return None, history

def secant(f, a, b, eps):
    history = []
    for _ in range(80):
        if f(b) == 0:
            return b, history
        diff = f(b)-f(a)
        if diff == 0:
            return None, history
        x = b-f(b)*(b-a)/diff
        history.append((a,b,x,f(x)))
        if abs(x-b) <= eps and abs(f(x)) <= eps:
            return x, history
        a,b = b,x
    return None, history

eps = 1e-10
for title, f, df, a, b in [
    ("1. Полином",lambda x:x**3-2*x-5,lambda x:3*x*x-2,2,3),
    ("2. Плохой старт",lambda x:x**3-2*x+2,lambda x:3*x*x-2,-2,-1),
    ("3. k=0.5",lambda x:math.cos(x)-0.5*x,lambda x:-math.sin(x)-0.5,0,2)]:
    print(title, "границы и знаки:", a,b,f(a),f(b))
    results = [bisection(f,a,b,eps), secant(f,a,b,eps), newton(f,df,a,eps)]
    for name,(root,rows) in zip(("Бисекция","Секущие","Ньютон"),results):
        print(name, "корень",root,"итерации",len(rows))
        if name != "Бисекция":
            for k,row in enumerate(rows,1): print(k,*row)
    if a==2:
        print("Отношение числа шагов бисекции к Ньютону:",len(results[0][1])/len(results[2][1]))
        print("Разброс корней:",max(r for r,h in results)-min(r for r,h in results))
    if a==-2:
        print("Ньютон из нуля:",newton(f,df,0,eps))
        print("Производные в 0 и 1 равны -2 и 1. Касательные возвращают нас по циклу 0 → 1 → 0.")
        xs=[j/100 for j in range(-300,301)]
        plt.plot(xs,[f(x) for x in xs])
        plt.axhline(0,color="black",linewidth=0.6)
        plt.xlabel("x"); plt.ylabel("f(x)")
        plt.savefig(Path(__file__).with_name("Полином.png"))
for k in (0.5,1,2,5):
    f=lambda x:math.cos(x)-k*x
    df=lambda x:-math.sin(x)-k
    x,h=newton(f,df,0,eps)
    print("k, корень, шаги:",k,x,len(h))
f=lambda x:math.cos(x)-0.5*x
df=lambda x:-math.sin(x)-0.5
ref=bisection(f,0,2,1e-15)[0]
for eps in (1e-4,1e-8,1e-12):
    x,h=newton(f,df,0,eps)
    print("Допуск, итерации, фактическая ошибка:",eps,len(h),abs(x-ref))
print("Квадратичная сходимость вблизи простого корня примерно удваивает число верных цифр. Число шагов зависит и от старта, и от параметра k; фиксированной прибавки на каждые два знака нет.")
