import itertools
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

out = Path(__file__).parent
def dominance(A):
    d = abs(A.diagonal())
    off = abs(A).sum(axis=1)-d
    return np.column_stack((d,off,d>off))

def jacobi(A,b,eps,max_iter,x0=None):
    if np.any(A.diagonal()==0):
        raise ValueError("Нулевой элемент диагонали")
    d=A.diagonal()
    rest=A-np.diag(d)
    x=np.zeros(len(b)) if x0 is None else x0.copy()
    journal=[]
    for k in range(1,max_iter+1):
        y=(b-rest@x)/d
        residual=np.linalg.norm(A@y-b,np.inf)
        step=np.linalg.norm(y-x,np.inf)
        journal.append((k,residual,step))
        x=y
        if residual<=eps: return x,np.array(journal),"сошёлся"
        if residual>1e100: return x,np.array(journal),"рост невязки выше 1e100"
    return x,np.array(journal),"лимит шагов"

for n in (20,50):
    h=1/(n+1)
    A=(2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1))/h**2
    exact_x=np.arange(1,n+1)*h
    exact=exact_x*(1-exact_x)/2
    print("n =",n,"строки |диагональ|, сумма остальных, строго:",dominance(A))
    x,j,status=jacobi(A,np.ones(n),1e-8,40000)
    print("n, итерации, макс. ошибка, статус:",n,len(j),max(abs(x-exact)),status)
    fig,ax=plt.subplots(1,2,figsize=(10,4))
    ax[0].plot(exact_x,exact,label="Точное"); ax[0].plot(exact_x,x,".",label="Якоби")
    ax[0].set(xlabel="Координата",ylabel="u(x)")
    for col,label in [(1,"Невязка"),(2,"Шаг")]: ax[1].semilogy(j[:,0],j[:,col],label=label)
    ax[1].set(xlabel="Итерация",ylabel="Норма ∞")
    for a in ax:a.legend()
    fig.tight_layout(); fig.savefig(out/f"Пуассон-{n}.png"); plt.close(fig)
print("Строгое преобладание есть лишь у крайних строк, у внутренних — равенство. Для этой матрицы спектральный радиус равен cos(π/(n+1)) и приближается к 1 при измельчении сетки.")

A=np.array([[1,2,-3,1],[4,-1,1,2],[2,3,1,-1],[1,-2,3,5]],float)
b=np.array([5,0,10,3],float)
def rho(A):
    return max(abs(np.linalg.eigvals(np.eye(len(A))-A/A.diagonal()[:,None])))
# Дополнительно находим наиболее быстро сходящуюся перестановку этих четырёх строк.
best=min(itertools.permutations(range(4)),key=lambda p:rho(A[list(p)]))
for label,p in [("Исходная",[0,1,2,3]),("Из условия",[1,0,3,2]),("Минимальный радиус",list(best))]:
    M,v=A[p],b[p]
    print(label,p,"радиус",rho(M),"диагональ, остальные, строго:",dominance(M))
    fig,ax=plt.subplots()
    for title,x0 in [("нули",np.zeros(4)),("единицы",np.ones(4)),("случайный",np.random.default_rng(0).normal(size=4))]:
        x,j,status=jacobi(M,v,1e-10,500,x0)
        print(title,status,len(j),"невязка",j[-1,1])
        ax.semilogy(j[:,0],j[:,1],label=title+" невязка")
        ax.semilogy(j[:,0],j[:,2],"--",label=title+" шаг")
    ax.set(xlabel="Итерация",ylabel="Норма ∞",title=label)
    ax.legend(); fig.tight_layout(); fig.savefig(out/(label+".png")); plt.close(fig)
print("Указанная в условии перестановка не создаёт строгого доминирования. Асимптотика определяется спектральным радиусом итерационной матрицы, а старт задаёт исходную ошибку. Радиус меньше единицы обеспечивает сходимость для любого старта.")
