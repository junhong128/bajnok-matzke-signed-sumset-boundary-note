from itertools import product,combinations
from collections import Counter
A=(-3,-1,1,3)
v={sum(a*b for a,b in zip(A,x))%11 for x in product(range(-3,4),repeat=4) if sum(map(abs,x))==3}
assert v==set(range(1,11))
def add(a,b):return ((a//11+b//11)%11)*11+(a+b)%11
table=[[add(i,j) for j in range(121)] for i in range(121)]
cnt=Counter()
for i,j,k in combinations(range(1,121),3):
    s=(0,i,j,k)
    cnt[len({table[table[a][b]][c] for a in s for b in s for c in s})]+=1
print(sorted(cnt.items()))
assert min(cnt)==10 and sum(cnt.values())==280840
from fractions import Fraction as F
from collections import Counter
def delta(p,k):
    if k==1:return 1
    b=1
    while b*p<k:b*=p
    return b*min(p,2*((k+b-1)//b)-1)
def ordinary(p,r,m,h):
    return min((1+h*((m-1)//p**i))*p**i for i in range(r+1))
def prob(z):return 1-F(3,4)**(z//2)*F(1,2)**(z%2)
passed=set();types=Counter();excess=[]
for p in range(3,16,2):
    if any(p%z==0 for z in range(2,p)):continue
    for r in range(2,6):
        n=p**r
        if n>240:continue
        for h in range(2,p):
            for m in range(2,n+1):
                H=h*(m-1)+1
                d=int((p-1)%h!=0)
                k=max(i for i in range(r+1) if p**i+d<=H)
                q=((H-d)//p**k-1)//h
                if m<=(q+1)*p**k:continue
                U=ordinary(p,r,m,h)
                if k==0:
                    assert d and H<p and H==U
                    types['boundary']+=1
                elif h==2:
                    assert 2*m<=n and min(delta(p,m),delta(p,2*m)-1)>U
                    types['double']+=1
                else:
                    assert U<n
                    for i in range(1,r):
                        e=p**i;t=(m+e-1)//e
                        B=e*ordinary(p,r-i,t,h)
                        assert B>U or (B==U and (p,r-i,h,t) in passed)
                    T=U-(h-2)*(m-1)
                    assert delta(p,m)>T
                    if 2*m<=n:
                        t=2*m
                        a=(prob(t)-prob(2))/(t-2);b=prob(2)-2*a
                        g=min(prob(j)-a*j-b for j in range(1,t,2))
                        assert min(a,b,g)>=0 and all(prob(j)>=a*j+b+g*(j%2) for j in range(1,t+1))
                        margin=a*t*(t-1)+b*(delta(p,t)-1)+g*t-T
                        assert margin>0
                        excess.append(margin)
                    types['other']+=1
                if k:passed.add((p,r,h,m))
print(types,min(excess))
assert types==dict(boundary=20,double=126,other=107)

