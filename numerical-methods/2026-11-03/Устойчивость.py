import math
import random
import platform
from pathlib import Path
import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps=60
def error(y,truth):
    return float(abs(mp.mpf(float(y))-truth)/abs(truth))
def naive(xs):
    total=0.
    for x in xs: total+=x
    return total
def chart(name,x,series):
    fig,ax=plt.subplots()
    for title,y in series.items():
        ax.loglog(x,np.maximum(y,1e-20),"o-",label=title)
    ax.set(xlabel="Аргумент / размер",ylabel="Относительная ошибка (пол 1e-20)")
    ax.legend();ax.grid(True,which="both",alpha=.2);fig.tight_layout()
    fig.savefig(Path(__file__).with_name(name+".png"));plt.close(fig)

print("1. cond sin(pi/2)=0, sqrt=0.5, log(1.001)=",1/math.log(1.001),"x−1=",1.000001/.000001)
print("По возрастанию: синус, корень, логарифм, разность. Последняя теряет относительную точность вблизи своего нуля.")
a,b=1+1e-8,1.;delta=1e-9
print("2. cond по a и b:",a/abs(a-b),b/abs(a-b),"абсолютная чувствительность",((a+delta-b)-(a-b))/delta)
print("Относительное изменение выхода",delta/abs(a-b),"предсказание cond·δa/a",a/abs(a-b)*delta/a)
print("3. ε | корни | сдвиг | сдвиг/ε")
for e in [1e-2,1e-4,1e-6]:
    h=math.sqrt(e);print(e,1-h,1+h,h,h/e)
print("Сдвиг пропорционален квадратному корню из возмущения, поэтому относительное усиление растёт.")
for x in [1.,1e-4,1e-8]: print("4. f(x)=x",x,"через большой сдвиг",(1e16+x)-1e16,"напрямую",x)
print("Сама задача имеет cond=1. Добавление большого смещения портит малые разряды, хотя математическое выражение эквивалентно.")
for b in [1e4,1e8,1e12]:
    truth=-2/(mp.mpf(b)+mp.sqrt(mp.mpf(b)**2-4))
    disc=math.sqrt(b*b-4)
    print("5. b, δ напр., δ уст.",b,error((-b+disc)/2,truth),error(-2/(b+disc),truth))
print("При 1e8 вычитание уже теряет существенную часть малой величины, при 1e12 даёт ноль.")
def cos_test(x,dt=float):
    t=dt(x)
    return (dt(1)-np.cos(t))/(t*t),dt(2)*(np.sin(t/dt(2))/t)**2
xs=[10.**(-k) for k in (2,4,6,8,10)]; bad=[];good=[]
for x in xs:
    ref=2*(mp.sin(mp.mpf(x)/2)/x)**2
    a,b=cos_test(x);bad.append(error(a,ref));good.append(error(b,ref));print("6.",x,bad[-1],good[-1])
chart("Косинус",xs,{"Прямо":bad,"Тождество":good})
print("Первое превышение 1%:",next(x for x,e in zip(xs,bad) if e>.01))
for x in [1e4,1e8,1e12,1e14,1e16]:
    truth=1/(mp.sqrt(mp.mpf(x)+1)+mp.sqrt(x))
    print("7.",x,error(math.sqrt(x+1)-math.sqrt(x),truth),error(1/(math.sqrt(x+1)+math.sqrt(x)),truth))
print("При больших x близкие корни округляются до одного значения. Рационализация сохраняет значащие цифры.")
for x in [1e-2,1e-8,1e-12,1e-16]:
    truth=mp.log1p(x)
    print("8.",x,error(math.log(1+x),truth),error(math.log1p(x),truth))
print("log1p вычисляет логарифм без предварительной потери малой добавки при сложении с единицей. expm1 аналогично сохраняет точность малой разности.")
sizes=[10**5,10**6,10**7]; errors={name:[] for name in ["цикл","sum","fsum"]}
for n in sizes:
    ref=mp.harmonic(n)
    for name,fn in zip(errors,[naive,sum,math.fsum]):
        errors[name].append(error(fn(1/k for k in range(1,n+1)),ref))
    print("9.",n,[v[-1] for v in errors.values()])
chart("Гармонический ряд",sizes,errors)
print("Превышения 1e-10 в цикле:",[n for n,e in zip(sizes,errors["цикл"]) if e>1e-10])
for x in [1e-2,1e-4,1e-6]:
    ref=2*(mp.sin(mp.mpf(x)/2)/x)**2
    for dt in [np.float32,np.float64]:
        a,b=cos_test(x,dt)
        ea,eb=error(a,ref),error(b,ref)
        print("10.",x,dt.__name__,ea,eb,"эффект замены алгоритма, порядки:",math.log10(ea/eb) if ea*eb else None)
print("При фиксированной формуле ошибки меняются с размером x и разрядностью. Замена формулы резко улучшает результат при том же x.")
x=1e-10
p=1-math.cos(x);q=math.fsum([1,-math.cos(x)])
print("11.",p==q,p,q,"эталон",mp.nstr(1-mp.cos(x),30))
print("Два алгоритма наследуют одинаковое округление cos. Их согласие не гарантирует точность.")
xs=np.logspace(2,16,15); bad=[];good=[]
for x in xs:
    ref=1/(mp.sqrt(mp.mpf(float(x))+1)+mp.sqrt(float(x)))
    bad.append(error(math.sqrt(x+1)-math.sqrt(x),ref))
    good.append(error(1/(math.sqrt(x+1)+math.sqrt(x)),ref))
print("12. Наклон прямого способа",np.polyfit(np.log10(xs),np.log10(bad),1)[0])
chart("Разность корней",xs,{"Вычитание":bad,"Сопряжённое":good})
print("Наклон близок по порядку к единице. У отдельных точек округления могут компенсироваться, поэтому одна точка ненадёжна.")
print("13. Python",platform.python_version(),"NumPy",np.__version__)
for seed in [42,42,43]:
    random.seed(seed)
    for a in [[random.random() for _ in range(100000)],np.random.default_rng(seed).random(100000)]:
        print(seed,repr(sum(a)),repr(math.fsum(a)),repr(float(np.sum(a))))
print("Одинаковые генератор, версия и seed повторяют последовательность. Разные порядки суммирования создают детерминированные расхождения, величина и знак которых могут меняться с выборкой.")
for data in [[1e300,1e-300,0,1e-320], [1e300,float("inf")], [1e300,float("nan")], [float("inf"),-float("inf")]]:
    for fn in [naive,math.fsum]:
        try:r=fn(data)
        except ValueError:r="неопределённая сумма бесконечностей"
        print("14.",data,fn.__name__,r)
print("Оба способа распространяют NaN. До агрегации стоит явно определить, допустимы ли пропуски и бесконечности.")
print("15. Цель: оценить точность ln(1+x) у нуля. Эталон mp.log1p, 60 десятичных знаков.")
for x in np.logspace(-16,-2,15):
    ref=mp.log1p(float(x));a=math.log(1+x);b=math.log1p(x)
    print(x,a,b,mp.nstr(ref,18),error(a,ref),error(b,ref))
print("При x порядка машинного эпсилон исходная сумма может округлиться к 1. При x=0.01 прямой способ пригоден для умеренной точности, а log1p сохраняет близкую к машинной относительную точность на всей сетке.")
