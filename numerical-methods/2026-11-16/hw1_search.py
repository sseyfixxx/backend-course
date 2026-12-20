import timeit
from pathlib import Path
import matplotlib.pyplot as plt

sizes=[100,1000,10000,100000]
results={name:[] for name in ("list","set","dict")}
print("n | list, мкс | set, мкс | dict, мкс | ускорение set | ускорение dict")
for n in sizes:
    values=range(n)
    for name,data in [("list",list(values)),("set",set(values)),("dict",{i:i for i in values})]:
        elapsed=min(timeit.repeat("-1 in data",globals={"data":data},number=1000,repeat=5))
        results[name].append(elapsed*1000)
    a,b,c=(v[-1] for v in results.values())
    print(n,a,b,c,a/b,a/c)
for name,times in results.items():plt.plot(sizes,times,"o-",label=name)
plt.xscale("log"); plt.yscale("log"); plt.grid(True,which="both",alpha=.2)
plt.xlabel("Размер коллекции"); plt.ylabel("Время одной проверки, мкс"); plt.legend()
plt.savefig(Path(__file__).with_name("hw1_search.png"),dpi=150,bbox_inches="tight")
