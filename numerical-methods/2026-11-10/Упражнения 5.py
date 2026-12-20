import math
import time
import tracemalloc
import numpy as np

def total(a):
    s = 0.0
    for x in a:
        s += x
    return s

def moments(a):
    s = squares = 0.0
    for x in a:
        s += x
        squares += x*x
    mu = s / len(a)
    return mu, math.sqrt(squares / len(a) - mu*mu)

def clip(a):
    result = []
    for x in a:
        if x < 0:
            result.append(0)
        elif x > 1:
            result.append(1)
        else:
            result.append(x)
    return result

def rows(m):
    result = []
    for row in m:
        s = 0.0
        for x in row:
            s += x
        result.append(s)
    return result

def center(m):
    means = [sum(col)/len(m) for col in zip(*m)]
    return [[x-mu for x,mu in zip(row,means)] for row in m]

def maximum(a):
    idx = 0
    for i,x in enumerate(a):
        if x > a[idx]:
            idx = i
    return a[idx], idx

def absolute(a):
    for i,x in enumerate(a):
        if x < 0:
            a[i] = -x
    return a

def measure(fn,a,mutates):
    best = math.inf
    for _ in range(3):
        data = a.copy() if mutates else a
        start = time.perf_counter()
        result = fn(data)
        best = min(best,time.perf_counter()-start)
    return best,result

def compare(n,py,vec,a,mutates=False,memory=False):
    items=a.tolist()
    t1,r1=measure(py,items,mutates)
    t2,r2=measure(vec,a,mutates)
    np.testing.assert_allclose(r1,r2,atol=1e-12,rtol=0 if n==2 else 1e-10)
    print(f'{n:2} | {a.size:9} | {1000*t1:9.3f} | {1000*t2:9.3f} | {t1/t2:.2f}×')
    if memory:
        for fn,data in ((py,items),(vec,a)):
            tracemalloc.start()
            out=fn(data)
            print(f'Пик дополнительных выделений {tracemalloc.get_traced_memory()[1]/2**20:.2f} МиБ')
            tracemalloc.stop()
    return t1/t2

rng=np.random.default_rng(42)
print('№ | элементы | Python мс | NumPy мс | ускорение')
speeds={size:compare(1,total,np.sum,rng.normal(size=size)) for size in (10**5,10**6,10**7)}
print('Первый размер с ускорением >10×:',next((k for k,v in speeds.items() if v>10),'нет'))
a=rng.normal(size=10**6)
m=rng.normal(size=(10**5,10))
compare(2,moments,lambda a:(a.mean(),a.std()),a)
compare(3,lambda a:[math.sin(x)+x*x for x in a],lambda a:np.sin(a)+a**2,a)
compare(4,clip,lambda a:np.clip(a,0,1),a)
print('Изменено элементов:',np.count_nonzero((a<0)|(a>1)))
compare(5,rows,lambda m:m.sum(axis=1),m)
compare(6,center,lambda m:m-m.mean(axis=0),m)
compare(7,maximum,lambda a:(a.max(),a.argmax()),a)
compare(8,lambda a:[x for x in a if x>0],lambda a:a[a>0],a,memory=True)
compare(9,absolute,lambda a:np.abs(a,out=a),a,mutates=True)
compare(10,lambda a:[x for x in a if -1<x<1],lambda a:a[(a>-1)&(a<1)],a)
