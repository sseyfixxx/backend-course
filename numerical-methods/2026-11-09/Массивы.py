import numpy as np

def task_1():
    a=np.arange(60).reshape(3,4,5)
    print(a.shape,a.ndim,a.size,a.dtype,a.strides,a.flags.c_contiguous)
    print("Шаги — смещения в байтах при увеличении каждого индекса на 1. В непрерывном массиве это 20, 5 и 1 размер элемента. Размер равен 3×4×5.")

def task_2():
    a=np.array([1,2,3,4])
    b=np.array([1,2,3],dtype=np.int8)
    print(a/2,a//2,a/2.,a.dtype,(a/2).dtype,(a//2).dtype,b+127,(b+127).dtype)
    print("Деление создаёт новый массив. Для int8 результат сложения сохраняет фиксированную ширину и оборачивается по модулю 256.")

def task_3():
    for kind in [np.float32,np.float64]:
        err=float(kind(.1))-.1
        print(kind.__name__,repr(err),f"{err:.20e}")
    print("В данном тесте эталон сам имеет тип float64, поэтому знаменатель отношения равен нулю. float32 экономит память, но плохо подходит для чувствительных вычислений с вычитанием близких чисел.")

def task_4():
    for a in [np.zeros((2,3),np.float64),np.zeros((2,3),np.float32),np.ones((2,3),np.int16),np.full((2,3),7,np.uint8)]: print(a.dtype,a.nbytes)
    print("На миллионе элементов разница 4 000 000 байт. При экономии памяти уменьшается точность мантиссы.")

def task_5():
    a=np.arange(24)
    x=a
    for shape in [(4,6),(2,3,4),(2,2,6),(24,)]:
        x=x.reshape(shape)
        print(x.shape,np.array_equal(a,x.ravel()))
    print("При совместимых шагах меняются только метаданные. Если новый порядок обхода невозможно описать шагами исходного буфера, потребуется копия.")

def task_6():
    m=np.arange(12).reshape(3,4)
    f=m.flatten(); r=m.ravel()
    print(f.base is None,r.base is not None)
    f[0]=999; r[1]=888
    print(m)
    print("flatten создаёт независимую копию, ravel по возможности делит память. Здесь изменение второго элемента видно в m.")

def task_7():
    v=np.arange(5)
    for label,x in [("ось столбца",v[:,None]),("ось строки",v[None,:]),("удаление единичной оси",np.squeeze(v[:,None])),("перестановка осей",np.arange(6).reshape(2,3).T),("таблица сложения",v[:,None]+v[None,:])]: print(label,x.shape,x)

def task_8():
    a=np.arange(6).reshape(2,3); b=a.T
    print(b.base is not None,a.strides,b.strides)
    b[0,1]=999
    print(a)
    print("Транспонирование меняет порядок осей и шагов. Данные разделяются, поэтому изменён a[1,0].")

def task_9():
    a=np.arange(6).reshape(2,3); b=np.arange(6).reshape(3,2)
    for x in [a@b,a.T@b.T,a*a]: print(x.shape,x)
    d=np.diag([2,3]);print(d*d,d@d)
    print("Поэлементные операции требуют совместимых осей; (2,3) и (3,2) не совместимы. Матричное умножение сворачивает общую внутреннюю ось.")

def task_10():
    m=np.arange(12).reshape(3,4)
    for axis in [0,1]:
        for fn in [np.sum,np.mean,np.argmax]:
            print(fn.__name__,"по столбцам" if axis==0 else "по строкам",fn(m,axis=axis))
    print("Первый столбец 0+4+8=12. argmax даёт индекс максимума вдоль свёрнутой оси.")

def task_11():
    x=np.random.default_rng(42).normal(size=(5,3))
    for keep in [False,True]:
        avg=x.mean(axis=0,keepdims=keep)
        print(avg.shape,(x-avg).shape,x.std(axis=1,keepdims=keep).shape)
    z=(x-x.mean(axis=1,keepdims=True))/x.std(axis=1,keepdims=True)
    print(z.mean(axis=1),z.std(axis=1))
    print("Размер (5,1) растягивается вдоль признаков и сохраняет коэффициент для каждой строки.")

def task_12():
    a=np.arange(10); b=a[2:5]; b[0]=999
    print(a)
    c=a[2:5].copy(); c[0]=-1;print(a,c)
    print("Срез экономит память при чтении подмассива. Перед экспериментальным изменением нужна копия, иначе исходные измерения испортятся.")

def task_13():
    a=np.random.default_rng(0).normal(size=20)
    for v in [a[a>0],a[(a>-1)&(a<1)],a[[0,5,10,15]],a[abs(a)>2]]: print(v.size,v)
    a[a<0]=0;print(a)
    print("Выборка четырёх индексов берёт элементы по номерам. Сначала объединяют две булевы маски исходной длины; отфильтрованные float не являются маской и могут иметь другую длину.")

def task_14():
    x=np.random.default_rng(1).normal(size=(100,3))
    z=(x-x.mean(0))/x.std(0)
    dist=np.linalg.norm(z[:,None,:]-z[None,:,:],axis=2)
    print(z.mean(0),z.std(0),dist.shape,np.allclose(dist.diagonal(),0),np.allclose(dist,dist.T))

def task_15():
    raw=np.random.default_rng(42).normal(20,2,(30,4));raw[7,2]=100
    print(raw.shape,raw.dtype,raw.size)
    mask=abs(raw-raw.mean(0))>3*raw.std(0)
    print(mask.sum(),np.argwhere(mask))
    clean=raw.copy(); clean[mask]=np.nan
    clean=np.where(np.isnan(clean),np.nanmean(clean,axis=0),clean)
    print("Исправленные значения",clean[mask])
    print(clean.T.shape,np.array_equal(clean.T.T,clean))
    print(clean.ravel().shape,np.array_equal(clean.ravel().reshape(30,4),clean))
    print(clean.mean(0),clean.std(0))
    z=(clean-clean.mean(0))/clean.std(0); print(z.mean(0),z.std(0))
    print("Копия сохранила исходный выброс для сверки. Транспонирование разделяет память. При нормировке вектор четырёх средних распространяется на 30 строк. Вектор из 30 средних без новой оси имел бы несовместимую форму.")

print("\nЗадача 1")
task_1()
print("\nЗадача 2")
task_2()
print("\nЗадача 3")
task_3()
print("\nЗадача 4")
task_4()
print("\nЗадача 5")
task_5()
print("\nЗадача 6")
task_6()
print("\nЗадача 7")
task_7()
print("\nЗадача 8")
task_8()
print("\nЗадача 9")
task_9()
print("\nЗадача 10")
task_10()
print("\nЗадача 11")
task_11()
print("\nЗадача 12")
task_12()
print("\nЗадача 13")
task_13()
print("\nЗадача 14")
task_14()
print("\nЗадача 15")
task_15()
