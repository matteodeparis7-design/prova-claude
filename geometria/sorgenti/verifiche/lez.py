from sympy import *
x,y,z,t,s,l=symbols('x y z t s lambda')
print("== L27 cono es1")
# eliminate t,s: x-1=(t-1)s, y-2=(t^2-2)s, z+3=3s
S=(z+3)/3; T=1+(x-1)/S
eq=expand(((y-2)-(T**2-2)*S)*3*(z+3))
print(factor(eq)); print("atteso:",expand(9*x**2+6*x*z-3*y*z-z**2-9*y-6*z))
def M4(c):  # coeff dict -> 4x4
    pass
def quad(F):
    v=[1,x,y,z]; P=Poly(F,x,y,z)
    A=zeros(4,4)
    for i in range(4):
        for j in range(4):
            mi=v[i]*v[j]
            if i==j: A[i,j]=P.coeff_monomial(mi) if i>0 else P.coeff_monomial(1)
            else: A[i,j]=P.coeff_monomial(v[i]*v[j] if (i>0 and j>0) else (v[max(i,j)]))/2
    return A
for name,F in [("es a",2*x**2+y**2+2*z**2-2*x*y+2*y*z+4*x-2*y),("es f",y**2-z**2+4*x*y-4*x*z-6*x+4*y+2*z+8),
 ("es g",4*x**2+5*y**2+5*z**2-2*y*z+8*x+8*y+8*z+1),("es h",x**2+2*y**2-z**2-2*x*z+4*y-4*z),
 ("es i",-x**2+y**2-2*x*z+2*y*z-4*x+4*y),("prof",2*x*y+2*x*z+2*y*z-1),("es2",5*x**2+8*y**2+5*z**2+6*x*z-8)]:
    A=quad(F); A00=A[1:,1:]
    print(name,"|A|=",A.det(),"rg",A.rank(),"|A00|=",A00.det(),"tr",A00.trace(),"eig",A00.eigenvals())
print("es a: retta",expand((2*x**2+y**2+2*z**2-2*x*y+2*y*z+4*x-2*y).subs({x:t,y:2*t,z:-t})))
print("es h centro",solve([2*x-2*z,4*y+4,-2*z-2*x-4],[x,y,z]))
print("es i fatt",factor(-x**2+y**2-2*x*z+2*y*z-4*x+4*y))
k=symbols('k'); F=(1+2*k)*x**2+y**2+z**2+2*k*y*z-k*z-1-k
A=quad(F); print("es3 A",A, "|A00|",factor(A[1:,1:].det()), "|A|",factor(A.det()))
for kv in [-Rational(1,2),1,-1]: print(" k",kv,A.subs(k,kv).det(),A[1:,1:].subs(k,kv).eigenvals())
print("L28 sezione |A| paraboloide", quad(x**2+y**2-z).det())
