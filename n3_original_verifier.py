from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN, setcontext

PREC = 80
down = Context(prec=PREC, rounding=ROUND_FLOOR)
up = Context(prec=PREC, rounding=ROUND_CEILING)
near = Context(prec=PREC, rounding=ROUND_HALF_EVEN)
setcontext(near)

class I:
    def __init__(self, a, b=None):
        self.lo = a if isinstance(a, D) else D(str(a))
        self.hi = self.lo if b is None else (b if isinstance(b, D) else D(str(b)))
    def __add__(self, o):
        o = iv(o)
        return I(down.add(self.lo, o.lo), up.add(self.hi, o.hi))
    __radd__ = __add__
    def __neg__(self):
        return I(self.hi.copy_negate(), self.lo.copy_negate())
    def __sub__(self, o): return self + -iv(o)
    def __rsub__(self, o): return iv(o) + -self
    def __mul__(self, o):
        o = iv(o)
        pairs = [(self.lo,o.lo),(self.lo,o.hi),(self.hi,o.lo),(self.hi,o.hi)]
        return I(min(down.multiply(a,b) for a,b in pairs), max(up.multiply(a,b) for a,b in pairs))
    __rmul__ = __mul__
    def __truediv__(self, o):
        o = iv(o)
        assert not o.lo <= 0 <= o.hi, ('zero divisor',o.lo,o.hi)
        return self * I(down.divide(D(1),o.hi), up.divide(D(1),o.lo))
    def __rtruediv__(self, o): return iv(o) / self
    def __pow__(self, n):
        assert n >= 0
        out, base = I(1), self
        while n:
            if n & 1: out = out * base
            n //= 2
            if n: base = base * base
        return out
    def exp(self):
        return I(near.exp(self.lo).next_minus(down), near.exp(self.hi).next_plus(up))
    def ln(self):
        assert self.lo > 0
        return I(near.ln(self.lo).next_minus(down), near.ln(self.hi).next_plus(up))
    def sqrt(self):
        assert self.lo >= 0
        low = D(0) if self.lo == 0 else near.sqrt(self.lo).next_minus(down)
        return I(low, near.sqrt(self.hi).next_plus(up))
    def mid(self): return near.divide(near.add(self.lo,self.hi),D(2))
    def widen(self, e):
        e = iv(e).hi
        return I(down.subtract(self.lo,e),up.add(self.hi,e))

def iv(x): return x if isinstance(x,I) else I(x)
def rat(a,b): return I(a)/b
def upper_sum(xs):
    out = D(0)
    for x in xs: out = up.add(out,x)
    return out
def atan_small(x,n):
    term, out = x, I(0)
    for k in range(n):
        out = out + ((-1)**k)*term/(2*k+1)
        term = term*x*x
    return out.widen(term/(2*n+1))
def sincos(x):
    assert max(abs(x.lo),abs(x.hi)) < 2
    xx, tc, ts, co, si = x*x, I(1), x, I(0), I(0)
    for k in range(35):
        co, si = co+tc, si+ts
        tc = -tc*xx/((2*k+1)*(2*k+2))
        ts = -ts*xx/((2*k+2)*(2*k+3))
    # Taylor remainder for |x|<2 is below 1e-75.
    return si.widen('1e-75'), co.widen('1e-75')
def clamp1(x): return I(max(x.lo,D(-1)),min(x.hi,D(1)))


# Fixed N=3 certificate; continuation below.

from fractions import Fraction
pi = 16*atan_small(rat(1,5),60)-4*atan_small(rat(1,239),20)
r, ln2, power = rat(1,3), I(0), rat(1,3)
for k in range(100):
    ln2=ln2+2*power/(2*k+1)
    power=power*r*r
ln2=ln2+I(0,(2*power/201/(1-r*r)).hi)
ln3=I(3).ln()
assert pi.lo>D('3.14') and pi.hi<rat(22,7).lo
assert ln3.lo>ln2.hi>0

R,L=rat(21,20),rat(21,10)
m=48
hp,eps,eta=rat(3,10),rat(3,5),rat(1,500)
c2,c3=ln2/I(2).sqrt(),ln3/I(3).sqrt()
assert L.hi<(4*ln2).lo and L.hi<(2*ln3).lo
prime_norm=c2*(1+I(5).sqrt())/2+c3
assert prime_norm.hi<rat(3,2).lo

# Midpoint harmonic upper bound for Euler's constant gives a tight lower c0.
harmonic=sum((rat(1,j) for j in range(1,4097)),I(0))
gamma_upper=(harmonic-I('4096.5').ln()).hi
c0lo=(-I(gamma_upper)-pi/2-3*ln2-pi.ln()).lo
assert c0lo>D('-5.372184')
print('c0 lower',c0lo,'joint prime norm upper',prime_norm.hi,flush=True)

# Analytic log-density curvature bound on |x|<=1.15.
_,co01=sincos(I('.1'))
assert (pi*I('-.1').exp()*co01).lo>D('2.82')
rt=I(0)
for n in range(2,9): rt=rt+I('2.14')*n**4*I(-D('2.82')*(n*n-1)).exp()
rt=rt+I('2.14')*9**4*I('-225.6').exp()/(1-rat(10,9)**4*I('-53.58').exp())
assert rt.hi<D('.0073')
assert (rat(73,10000)/(1-rat(73,10000))).hi<D('.0074')
assert (pi*I('2.3').exp()).hi<D('31.4')
q=I('.48');y=I('31.4')
assert (2*y-I('4.5')+I('.5')+I('.148')).hi<60
assert (I('4.5')+2*q/(1-q)+I('.148')).hi<60
assert (4*y+4*q/(1-q)**2+1+I('5.92')).hi<145
curvature=1045
assert 145+60**2//4==curvature
relative_theta=I('2.14')*4**4*(-15*pi).exp()/(1-rat(5,4)**4*(-9*pi).exp())
assert relative_theta.hi<D('2e-18')

def diaglow(j):
    t=j*pi/L;t2=t*t;out=I(0)
    for k in range(1024):
        qq=rat(4*k+1,2)
        out=out+2*t2/(qq*(qq*qq+t2))
    return down.add(out.lo,c0lo)
diags=[diaglow(j) for j in range(m)]
high=down.subtract(diaglow(m),D('1.5'))
assert high>(hp+eps).hi
print('high-block lower',high,'required',(hp+eps).hi,flush=True)

def aval3(x):
    Y=pi*(2*x).exp();E=(-Y).exp();out=I(0)
    for n in range(1,4):
        yy=n*n*Y
        out=out+(2*yy*yy-3*yy)*(E**(n*n))
    return 2*out/(1+(-x).exp())
def trigtable(angle,n):
    ss,cc=sincos(angle)
    sins=[I(0),ss];coss=[I(1),cc]
    for k in range(2,n+1):
        sins.append(clamp1(2*cc*sins[-1]-sins[-2]))
        coss.append(clamp1(2*cc*coss[-1]-coss[-2]))
    return sins,coss

# A positive, cellwise log-linear upper density for the exact b.
nc=1024
h=R/nc
guard=up.quantize((curvature*h*h/8).hi,D('1e-40'))
uppers=[];widths=[]
for j in range(nc+1):
    # Fixed terminating-decimal nodes, not arbitrary-grid floating nodes.
    x=I(D(j)*D('1.05')/D(nc))
    aa=aval3(x)
    blog=(aa/(hp*aa+eta)).ln()
    u=up.quantize(up.add(blog.hi,D('2e-18')),D('1e-40'))
    uppers.append(u);widths.append(up.subtract(u,blog.lo))
nodewidth=max(widths)
assert nodewidth<D('3e-18')
rho=(I(nodewidth)+2*I(guard)).exp()
assert rho.hi<D('1.0003')
print('log-linear relative factor upper',rho.hi,'node width',nodewidth,flush=True)

maxk=2*m-2
step=pi/(2*nc)
sb,cb=trigtable(step,maxk)
beta=[k*step for k in range(maxk+1)]
mom=[I(0) for _ in range(maxk+1)]
for j in range(nc):
    delta=I(uppers[j+1])-I(uppers[j])
    assert max(abs(delta.lo),abs(delta.hi))<D('.1')
    ed=delta.exp();start=(I(uppers[j])+I(guard)).exp()
    sp,cp=trigtable(j*step,maxk)
    # exprel(delta): a removable zero is never divided by.
    term=I(1);er=I(1)
    for k in range(1,30):
        term=term*delta/(k+1);er=er+term
    er=er.widen('1e-60')
    mom[0]=mom[0]+h*start*er
    for k in range(2,maxk+1,2):
        nr=ed*cb[k]-1;ni=ed*sb[k]
        den=delta*delta+beta[k]*beta[k]
        assert den.lo>0
        re=(nr*delta+ni*beta[k])/den
        im=(ni*delta-nr*beta[k])/den
        mom[k]=mom[k]+h*start*(cp[k]*re-sp[k]*im)
    if j%256==0:print('upper-density cell',j,'of',nc,flush=True)
for k in range(0,maxk+1,2):mom[k]=((-1)**(k//2))*mom[k]/R
print('upper-density exact cell integrals complete',flush=True)

# Closed overlap integrals, including all mixed-prime intermediate supports.
positions={-2:-ln3,-1:-ln2,0:I(0),1:ln2,2:ln3}
coeff={-2:c3,-1:c2,1:c2,2:c3}
norms=[(1/L).sqrt()]+[(2/L).sqrt()]*(m-1)
J=[[I(0) for _ in range(m)] for _ in range(m)]
J2=[[I(0) for _ in range(m)] for _ in range(m)]
def rotate(ss,cc,j):
    mode=j%4
    if mode==0:return ss,cc
    if mode==1:return cc,-ss
    if mode==2:return -ss,-cc
    return -cc,ss
def add_overlap(target,ta,tb,weight):
    a,b=positions[ta],positions[tb]
    highpos=positions[max(0,ta,tb)];lowpos=positions[min(0,ta,tb)]
    length=L-highpos+lowpos
    if length.hi<=0:return
    assert length.lo>0,('uncertain overlap',ta,tb)
    thd=pi*length/(2*L)
    tha=pi*(a-(highpos+lowpos)/2)/L
    thb=pi*(b-(highpos+lowpos)/2)/L
    sd,cd=trigtable(thd,maxk)
    sa,ca=trigtable(tha,m-1);sb0,cb0=trigtable(thb,m-1)
    PA=[rotate(sa[i],ca[i],i) for i in range(m)]
    PB=[rotate(sb0[i],cb0[i],i) for i in range(m)]
    sinc=[I(1)]+[sd[k]/(k*thd) for k in range(1,maxk+1)]
    for i in range(m):
        for j in range(i,m):
            if (i+j)%2:continue # The full paired-shift sum has exact parity.
            sina,cosa=PA[i];sinb,cosb=PB[j]
            cm=cosa*cosb+sina*sinb
            cp=cosa*cosb-sina*sinb
            val=norms[i]*norms[j]*length/2*(cm*sinc[abs(i-j)]+cp*sinc[i+j])
            target[i][j]=target[i][j]+weight*val
for b in [-2,-1,1,2]:add_overlap(J,0,b,coeff[b])
for a in [-2,-1,1,2]:
    for b in [-2,-1,1,2]:add_overlap(J2,a,b,coeff[a]*coeff[b])
for i in range(m):
    for j in range(i):J[i][j]=J[j][i];J2[i][j]=J2[j][i]
CJ=[[J2[i][j]-sum((J[i][k]*J[k][j] for k in range(m)),I(0)) for j in range(m)] for i in range(m)]
print('closed prime and mixed-prime matrices complete',flush=True)

sqrt2=I(2).sqrt()
def chentry(i,j):
    if (i+j)%2:return I(0)
    if i==0 and j==0:return mom[0]
    if i==0:return sqrt2*mom[j]
    if j==0:return sqrt2*mom[i]
    return mom[abs(i-j)]+mom[i+j]
quant=D('1e-20')
def rounded(x):return near.quantize(x,quant)
def radius(intervals,mids):
    return max(upper_sum(max(up.subtract(intervals[i][j].hi,mids[i][j]),up.subtract(mids[i][j],intervals[i][j].lo)) for j in range(len(mids))) for i in range(len(mids)))
def rational_ldl(mat):
    n=len(mat);ls=[[Fraction(0) for _ in range(n)] for _ in range(n)];ds=[]
    for j in range(n):
        p=mat[j][j]-sum((ls[j][k]**2*ds[k] for k in range(j)),Fraction(0))
        assert p!=0,('zero exact pivot',j)
        ds.append(p);ls[j][j]=Fraction(1)
        for i in range(j+1,n):
            ls[i][j]=(mat[i][j]-sum((ls[i][k]*ls[j][k]*ds[k] for k in range(j)),Fraction(0)))/p
    return ds
for parity in [0,1]:
    inds=list(range(parity,m,2));n=len(inds)
    ci=[[chentry(i,j) for j in inds] for i in inds]
    cm=[[rounded(ci[i][j].mid()) for j in range(n)] for i in range(n)]
    crad=radius(ci,cm)
    assert crad<D('1e-17'),('C radius',crad)
    cup=[[Fraction(cm[i][j])+(Fraction(1,10**17) if i==j else 0) for j in range(n)] for i in range(n)]
    ki=[[-J[i][j]-CJ[i][j]/eps+(I(diags[i])-hp if i==j else I(0)) for j in inds] for i in inds]
    km=[[rounded(((ki[i][j]+ki[j][i])/2).mid()) for j in range(n)] for i in range(n)]
    krad=radius(ki,km)
    assert krad<D('1e-14'),('K radius',krad)
    klo=[[Fraction(km[i][j])-(Fraction(1,10**14)+Fraction(1,1000) if i==j else 0) for j in range(n)] for i in range(n)]
    block=[[-cup[i][j] for j in range(n)]+[Fraction(int(i==j)) for j in range(n)] for i in range(n)]
    block += [[Fraction(int(i==j)) for j in range(n)]+klo[i] for i in range(n)]
    piv=rational_ldl(block)
    neg=sum(p<0 for p in piv);pos=sum(p>0 for p in piv)
    assert all(p<0 for p in piv[:n])
    print('EXACT N3 parity',parity,'C radius',crad,'K radius',krad,'negative',neg,'positive',pos,flush=True)
    assert neg==n+(1 if parity==0 else 0)

# Rational whole-line and norm-tail constants.
env=41*(4*R-pi*(2*R).exp()).exp()
assert env.hi<rat(1,25000000).lo
cross=Fraction(36,7)+Fraction(5,7)+Fraction(4,3)
assert cross/Fraction(5000)<Fraction(3,2000)
assert Fraction(25,3)*Fraction(1,25000000)==Fraction(1,3000000)
gamma=Fraction(497,1000)
schur=gamma+Fraction(3,2000)**2/(Fraction(3,1000)-Fraction(1,3000000))
assert schur<Fraction(249,500)
tail=I(0)
for n in range(4,33):
    base=next(p for p in range(2,n+1) if n%p==0);k=n
    while k%base==0:k//=base
    if k==1:tail=tail+82*I(base).ln()*n*I(n).sqrt()*(-n*pi).exp()
q=(-pi).exp();nn=33
tail=tail+82*q**nn*(nn*nn/(1-q)+2*nn*q/(1-q)**2+q*(1+q)/(1-q)**3)
assert tail.hi<rat(1,500).lo
print('N3 tail upper',tail.hi,flush=True)
print('N3 CERTIFICATE PASSED: core lambda2 > 249/500; whole lambda2(A3) > 497/1000; gap(A) > 99/200. Fixed cutoff only; not RH.',flush=True)

