import numpy as np
def gauss_solve(A,b,pivot):
    m=np.column_stack((A,b)).astype(float)
    print("Расширенная матрица",m,sep="\\n")
    n=len(b)
    swaps=0
    for j in range(n):
        best=j+np.argmax(abs(m[j:,j])) if pivot else j
        if best!=j:
            m[[j,best]]=m[[best,j]]
            swaps+=1
        if abs(m[j,j])<=np.finfo(float).eps*np.linalg.norm(A,np.inf):
            raise ArithmeticError("Непригодный ведущий элемент")
        print("шаг",j+1,"опорный элемент",m[j,j])
        for i in range(j+1,n):
            factor=m[i,j]/m[j,j]
            m[i,j:]-=factor*m[j,j:]
            print("строка",i+1,"множитель",factor,"результат",m[i])
    x=np.zeros(n)
    for i in reversed(range(n)):
        x[i]=(m[i,-1]-m[i,i+1:n]@x[i+1:])/m[i,i]
    return x,swaps

for label,A,b in [
    ("Первая",[[2,4,-2],[1,3,1],[3,5,-3]],[2,7,1]),
    ("A",[[10,2,1],[1,8,2],[2,1,12]],[13,11,15]),
    ("B",[[1,2,10],[2,8,1],[12,1,2]],[13,11,15])]:
    A=np.array(A,float); b=np.array(b,float)
    diag=abs(A.diagonal()); rest=abs(A).sum(axis=1)-diag
    print(label,"|диагональ|, сумма остальных, строго:",np.column_stack((diag,rest,diag>rest)))
    print("Определитель, ранг, cond₂:",np.linalg.det(A),np.linalg.matrix_rank(A),np.linalg.cond(A))
    ref=np.linalg.solve(A,b)
    for pivot in [False,True]:
        x,swaps=gauss_solve(A,b,pivot)
        print("pivot | x | совпадает | перестановки | ошибка ∞ | подстановка")
        print(pivot,x,np.allclose(x,ref),swaps,np.linalg.norm(x-ref,np.inf),A@x)
print("В первой системе выбор 3 вместо 2 ограничивает модули множителей единицей. Оба способа решают эту систему; различия относятся к округлению.")
print("У A диагональное преобладание способствует устойчивому исключению. В B выбор 1 вместо 12 даёт большой множитель, что может усилить округление. Здесь B получена перестановкой столбцов A, её cond₂ та же: замена ведущего элемента улучшает ход исключения, но не меняет обусловленность задачи.")
