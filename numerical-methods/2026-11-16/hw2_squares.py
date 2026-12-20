import timeit
import tracemalloc
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

sizes=[50000,200000,800000]
methods={"append":"out=[]\nfor i in range(N):\n    out.append(i*i)",
         "comprehension":"out=[i*i for i in range(N)]",
         "map":"out=list(map(lambda i:i*i,range(N)))"}
fig,(times,mem)=plt.subplots(1,2,figsize=(13,5))
for idx,(name,code) in enumerate(methods.items()):
    sec=[]; mib=[]
    for n in sizes:
        sec.append(min(timeit.repeat(code,globals={"N":n},repeat=5,number=1)))
        tracemalloc.start()
        exec(code,{"N":n})
        mib.append(tracemalloc.get_traced_memory()[1]/2**20)
        tracemalloc.stop()
        print(name,n,sec[-1],"с",mib[-1],"МиБ")
    times.plot(sizes,sec,"o-",label=name)
    mem.bar(np.arange(3)+(idx-1)*.25,mib,.25,label=name)
times.set(xlabel="N",ylabel="Время, с")
mem.set_xticks(range(3),[f"N={n}" for n in sizes])
mem.set_ylabel("Пиковая память, МиБ")
for ax in (times,mem):ax.legend()
fig.savefig(Path(__file__).with_name("hw2_squares.png"),dpi=150,bbox_inches="tight")
print("Одинаковый результат определяет пик памяти. Включение списка избегает отдельного вызова append. Вариант map вызывает lambda на каждом элементе.")
