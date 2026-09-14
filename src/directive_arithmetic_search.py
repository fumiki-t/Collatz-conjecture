"""Exact finite diagnostics for a nonstationary two-letter substitution proposal.
No finite output is a proof of the infinite theorem.
"""
from __future__ import annotations
from pathlib import Path
from itertools import product
from fractions import Fraction
from functools import lru_cache
import hashlib,json,math,sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
BASE=Path(__file__).resolve().parent
Y=sp.Symbol('y')
A=('01100','11110'); B=('00110','11011'); C=('01100110','11110110')
NAMES=('switch5','squares5','mixed58','negative_prefix','zero_prefix')

def morph(name:str,k:int)->tuple[str,str]:
    if name=='negative_prefix' and k==0:return ('11','10')
    if name=='zero_prefix' and k==0:return ('01','10')
    if name in ('negative_prefix','zero_prefix'):
        name='switch5'; k-=1
    if name=='switch5':return B if k.bit_count()%2 else A
    if name=='squares5':return B if math.isqrt(k)**2==k else A
    if name=='mixed58':return C if k.bit_count()%2 else A
    raise ValueError(name)

def prefix(name:str,level:int,n:int)->str:
    if n==0:return ''
    maps=[]; scale=1;k=level
    while scale<n:
        uv=morph(name,k); maps.append(uv); scale*=len(uv[0]);k+=1
    w='1'
    for u,v in reversed(maps):w=''.join(u if c=='0' else v for c in w)
    return w[:n]

def enc(expr):
    if expr==0:return {}
    return {str(a[0]):int(b) for a,b in sp.Poly(expr,Y).terms()}

def normalize(polys):
    pp=[sp.Poly(z,Y) for z in polys]
    g=pp[0]
    for z in pp[1:]:g=sp.gcd(g,z)
    if g.is_zero:raise ValueError('zero auxiliary')
    return [sp.exquo(z,g).as_expr() for z in pp]

@lru_cache(None)
def aux(word21:str):
    if len(word21)!=21:raise ValueError('21 bits required')
    h=0;coeff=[]
    for b in word21:
        coeff.append(Y**h if b=='1' else sp.S.Zero);h+=b=='1'
    mat=sp.Matrix([[coeff[k-i] for i in range(11)] for k in range(11,21)])
    ns=DomainMatrix.from_Matrix(mat).nullspace().to_Matrix()
    qs=normalize(list(ns.row(0)))
    ps=[-sp.expand(sum(qs[i]*coeff[k-i] for i in range(k+1))) for k in range(11)]
    pp=normalize(ps+qs)
    return {'p':[enc(z) for z in pp[:11]],'q':[enc(z) for z in pp[11:]]}

def coeff_res(word,a,j):
    h=[0]
    for ch in word:h.append(h[-1]+(ch=='1'))
    d={}
    if j<11:
        d.update({int(e):int(c) for e,c in a['p'][j].items()})
    for i in range(11):
        pos=j-i
        if 0<=pos<len(word) and word[pos]=='1':
            for e,c in a['q'][i].items():
                p=int(e)+h[pos];d[p]=d.get(p,0)+c
    return {str(e):c for e,c in d.items() if c}

def homo(poly,yn,yd):
    d=max(map(int,poly),default=0)
    return sum(c*yn**int(e)*yd**(d-int(e)) for e,c in poly.items())

def v2(n):
    if n==0:raise ValueError('zero valuation')
    n=abs(n);return (n&-n).bit_length()-1

def source(word):
    q=0;b=0;two=1
    for bit in word:
        if bit=='1': b=3*b+two;q+=1
        two*=2
    return -b*pow(pow(3,q,two),-1,two)%two

def tower(name,k):
    R=1;D=1;P=0;cost=0;fac=1;loss=0;steps=[]
    for i in range(k):
        u,v=morph(name,i);r=len(u);q0=u.count('1');delta=v.count('1')-q0
        j0=next(j for j in range(r) if u[j]!=v[j])
        steps.append([r,q0,delta,R,P,D,j0])
        cost+=(2*r-1)*(R+abs(D));fac*=4*r;loss+=j0*R
        R,P,D=r*R,r*P+q0*D,delta*D
    return R,P,D,cost,fac,loss,steps

def certificates():
    out=[];pool={}
    for name in NAMES:
        for bound in (8,32,128,512):
            for k in range(1,10):
                R,P,D,cost,fac,loss,steps=tower(name,k)
                w=prefix(name,k,512); ap=aux(w[:21]);pool[w[:21]]=ap
                dy=max([int(e) for p in ap['p']+ap['q'] for e in p] or [0])
                cn=sum(abs(c) for p in ap['p']+ap['q'] for c in p.values())
                yn=3**max(-D,0);yd=3**max(D,0)
                for order in range(512):
                    pol=coeff_res(w,ap,order); num=homo(pol,yn,yd)
                    if num:break
                else:continue
                if order<21:raise ValueError('auxiliary vanishing broken')
                nu=v2(num)
                if nu>=R:continue
                exponent=10*R+dy*abs(D)+cost
                lo=1<<(order*R+nu)
                hi=3*(1<<bound)*cn*fac*3**exponent
                if lo<=hi:continue
                N=order*R+nu+loss+1
                word=prefix(name,0,N);rN=source(word)
                if rN<=1<<bound:raise ValueError('literal residue contradicts certificate')
                row=dict(name=name,bound_power=bound,level=k,R=R,P=P,D=D,
                         auxiliary_key=w[:21],leading_order=order,leading_poly=pol,
                         leading_v2=nu,degree_y=dy,aux_norm=cn,height_cost=cost,
                         height_factor=fac,height_exponent=exponent,valuation_loss=loss,
                         prefix_length=N,word_sha256=hashlib.sha256(word.encode()).hexdigest(),
                         source_bits=rN.bit_length(),source_hex_sha256=hashlib.sha256(hex(rN).encode()).hexdigest())
                out.append(row)
                print(name,bound,'level',k,'order',order,'N',N,'sourcebits',rN.bit_length(),flush=True)
                break
            else:raise ValueError(('no finite certificate',name,bound))
    return pool,out

def compositional():
    rows=[]
    for k in range(5):
        for inds in product(range(3),repeat=k):
            R=1;D=1;P=0
            for i in inds:
                u,v=(A,B,C)[i];r=len(u);q0=u.count('1');dl=v.count('1')-q0
                R,P,D=r*R,r*P+q0*D,dl*D
            images=['0','1']
            for i in reversed(inds):
                u,v=(A,B,C)[i]
                images=[''.join(u if x=='0' else v for x in s) for s in images]
            if len(images[0])!=R or images[0].count('1')!=P or images[1].count('1')!=P+D:
                raise ValueError('nonstationary count identity')
            if 3*(P+D)!=2*R+2**k:raise ValueError('aperiodic discrepancy identity')
            rows.append(dict(schedule=list(inds),R=R,P=P,D=D,images_sha256=[hashlib.sha256(s.encode()).hexdigest() for s in images]))
    return rows

def regressions():
    # Deliberately distinct from normalized rational-state reconstruction.
    flat=[]
    for shift in range(11):
        patterns=[('',p) for p in ('0','1','01','10') if len(p)+shift<=10]
        if shift==10:patterns=[('','0'),('1','0')]
        for pre,period in patterns:
            w=(pre+period*4096)[:4096]
            for num,den in ((1,3),(-1,1)):
                seen={}
                for j in range(11,1036):
                    state=w[j:j+10]
                    if state in seen:
                        i=seen[state];break
                    seen[state]=j
                flat.append(dict(pre=pre,period=period,shift=shift,b_num=num,b_den=den,i=i,j=j,n=4096-shift-j))
    words={'','1'*64,'0'*64,'10'*32}
    for m in range(1,13):
        for x in (2**m-1,8**m-5):
            w=''
            for _ in range(40):
                b=x%2;w+=str(b);x=(3*x+1)//2 if b else x//2
            words.add(w)
    for n in range(1,4):words.update(''.join(x) for x in product(('110','111'),repeat=n))
    words.update('11101'*r+'1100'*s for r in range(5) for s in range(5))
    families=[dict(word=w,source=source(w)) for w in sorted(words,key=lambda x:(len(x),x))]
    delay=[]
    for k in range(7):
        w='11'
        for _ in range(k):w=''.join(('010','101')[int(c)] for c in w)
        n=3**k;w=w[:n+1]
        delay.append(dict(k=k,match_length=n,word_sha256=hashlib.sha256(w.encode()).hexdigest(),source=source(w[:n]),next_source=source(w)))
    return dict(schema_version=1,flatness=flat,families=families,uniform_delay=delay,proves_collatz=False)


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--artifact-dir',type=Path,default=Path('artifacts'))
    directory=parser.parse_args().artifact_dir
    directory.mkdir(parents=True,exist_ok=True)
    pool,cert=certificates();rows=compositional()
    evidence={'format':'nonstationary-substitution-v1','status':'VERIFIED_FINITE',
              'proves_collatz':False,'auxiliaries':pool,'certificates':cert,'compositions':rows,
              'flatness_constants':{'degree':10,'states':1024,'last_second_start':1035,'test_coefficients':4096,'repeat_margin':2016},
              'height_gap':{'two':2**21,'three':3**13}}
    (directory/'directive_arithmetic_evidence.json').write_text(json.dumps(evidence,indent=2,sort_keys=True)+'\n')
    (directory/'directive_arithmetic_regressions.json').write_text(json.dumps(regressions(),indent=2,sort_keys=True)+'\n')
    print('counts',len(pool),len(cert),len(rows),flush=True)
if __name__=='__main__':main()
