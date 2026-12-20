import math
import random
from decimal import Decimal as D, getcontext
from pathlib import Path
import matplotlib.pyplot as plt

getcontext().prec=50
def relative_error(approx,exact):
    return abs(approx-exact)/abs(exact) if exact else float("inf")

pairs=[(3.14,math.pi),(2.718,math.e),(9.8,9.81),(.333,1/3)]
for x,y in pairs: print("1,3",x,"Δ",abs(x-y),"δ%",100*relative_error(x,y))
print("От меньшей ошибки к большей: абсолютная",[x for x,y in sorted(pairs,key=lambda p:abs(p[0]-p[1]))],"относительная",[x for x,y in sorted(pairs,key=lambda p:relative_error(*p))])
print("2. Мост: 3 м, 0.24%. Болт: 0.3 мм, 3%. Мост имеет большее отклонение в одних единицах, а болт — большую долю ошибки.")
print("3. Для нулевого эталона:",relative_error(1,0))
print("4. Из 0.999 y ≤ 47.3 ≤ 1.001 y следует",47.3/1.001,47.3/.999)
print("5. |T| ≤ 60 °C. При равенстве гарантии равны, выше порога лучше абсолютная гарантия A.")
print("6. 4.520e-3 (4); 1.2e3 (2, возможны также 3 или 4); 1.200e0 (4); 1.003e1 (4); 3.050e-2 (4); 2.5e5 (2, возможны до 6). Конечные нули целых чисел неоднозначны без указания точности.")
print("7. 4.74 ± 0.02: три значащие цифры, последняя в разряде сотых. Дополнительные десятичные знаки скрывают масштаб неопределённости.")
rng=random.Random(42)
xs=[rng.randrange(10)+.5 for _ in range(10**6)]
print("8.",list(map(round,[.5,1.5,2.5,3.5,-.5,-1.5,-2.5])))
print("Сдвиг округления вверх / к чётному:",sum(math.floor(x+.5)-x for x in xs),sum(round(x)-x for x in xs))
print("У половинок округление к чётному чередует направление, тогда как вверх даёт систематические +0.5 на операцию.")
def naive(xs):
    total=0.
    for x in xs: total+=x
    return total
terms=[1/k for k in range(1,101)]
ref=math.fsum(terms)
for name,val in [("без округления",naive(terms)),("каждый член округлён",naive(map(lambda t:round(t,3),terms)))]:
    print("9.",name,val,abs(val-ref),relative_error(val,ref))
print("Отношение ошибок:",abs(naive([round(t,3) for t in terms])-ref)/abs(naive(terms)-ref) if naive(terms)!=ref else "не определено: ошибка без округления равна нулю")
print("Округлять следует в конце вычисления.")
v=.1+.2
print("10.",repr(v),v==.3,math.isclose(v,.3),abs(v-.3),relative_error(v,.3))
print("Десятая доля записывается бесконечной двоичной дробью. Память хранит конечное приближение. Сложение округляет результат ещё раз.")
v=(1+1e-15)-1
print("11. Разность",v,"относительная ошибка",relative_error(v,1e-15))
b=1e8
disc=math.sqrt(b*b-4)
q=-(b+disc)/2
exact=-D(2)/(D('1e8')+(D('1e16')-4).sqrt())
for x in [(-b+disc)/2,1/q]:print("Малый по модулю корень",x,"ошибка",abs(D.from_float(x)-exact))
print("Произведение корней равно 1. Восстановление малого корня через большой обходит вычитание близких величин.")
arr=[.1]*10**6
for fn in [naive,sum,math.fsum]:
    s=fn(arr); print("12.",fn.__name__,s,abs(s-1e5),relative_error(s,1e5))
print("Нулевая наблюдаемая ошибка означает совпадение с представимым эталоном; конечное отношение к нулевой ошибке не определено.")
arr=[1e-10]*500000+[1e6]*500000
for v in [naive(arr),naive(reversed(arr))]:print("13.",v,"Δ",abs(v-math.fsum(arr)))
print("Если начать с малых слагаемых, их сумма успевает вырасти. Малые добавки могут потеряться, когда шаг между соседними большими float превышает их размер.")
x=1.; ideal=D(1); steps=[]; errors=[]
for i in range(1,10001):
    x*=1.0001; ideal*=D('1.0001')
    if i%100==0:
        steps.append(i); errors.append(float(abs(D.from_float(x)-ideal)/ideal))
print("14. Итог",x,ideal,"δ",errors[-1])
plt.semilogy(steps,errors); plt.xlabel("Умножений"); plt.ylabel("Относительная ошибка")
plt.savefig(Path(__file__).with_name("Накопление.png"))
print("Ошибку вносит исходное двоичное приближение множителя и округление каждого произведения. Общая ошибка обычно растёт, отдельные округления могут компенсироваться.")
getcontext().prec=28
coins=0; balance=0.; exact=D(0); cent=D("0.01")
for _ in range(10**6):
    coins+=1; balance+=.01; exact+=cent
print("15.",balance,exact,coins,"коп.", "Δ",abs(D.from_float(balance)-exact),"δ%",100*abs(D.from_float(balance)-exact)/exact)
print("Десятичный счёт и целые копейки точно представляют этот шаг. Float накапливает отклонение даже при одинаковых начислениях.")

x=1.; reached={eps:None for eps in (1e-9,1e-6,1e-3)}
for i in range(1,10001):
    x*=1.0001
    err=relative_error(x,math.exp(i*math.log(1.0001)))
    for eps in reached:
        if err>eps and reached[eps] is None: reached[eps]=i
print("Пороги относительно exp(i*log(1.0001)), None = не превышен",reached)
