"""Read-only finite checker; imports no generator or computer algebra package.
This checks finite arithmetic, not the universal nonstationary theorem.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import json,hashlib,math,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
BASE=Path(__file__).resolve().parents[1]
PATTERNS=(('01100','11110'),('00110','11011'),('01100110','11110110'))
NAMES=('switch5','squares5','mixed58','negative_prefix','zero_prefix')

def need(x,msg):
    if not x:raise ValueError(msg)

def rule(name,k):
    if name in ('negative_prefix','zero_prefix'):
        if k==0:return ('11','10') if name=='negative_prefix' else ('01','10')
        k-=1;name='switch5'
    if name=='switch5':idx=sum(int(c) for c in bin(k)[2:])%2
    elif name=='squares5':idx=int(any(j*j==k for j in range(math.isqrt(k)+1)))
    elif name=='mixed58':idx=2*(sum(int(c) for c in bin(k)[2:])%2)
    else:raise ValueError('name')
    return PATTERNS[idx]

@lru_cache(None)
def bit(name,k,n):
    if n==0:return '1'
    u,v=rule(name,k);j=n%len(u)
    return (u if bit(name,k+1,n//len(u))=='0' else v)[j]

@lru_cache(None)
def word(name,k,n):return ''.join(bit(name,k,i) for i in range(n))

def polycheck(p):
    need(type(p)==dict,'polynomial dict')
    for e,c in p.items():
        need(type(e)==str and e.isascii() and e.isdigit() and len(e)<=3 and str(int(e))==e and int(e)<=600,'bounded canonical degree')
        need(type(c)==int and c!=0,'integer coefficient')

def plus(a,b):
    r=dict(a)
    for e,c in b.items():r[e]=r.get(e,0)+c
    return {e:c for e,c in r.items() if c}

def coeffs(w,a,length):
    out=[{} for _ in range(length)]
    for i,p in enumerate(a['p']):
        if i<length:out[i]=plus(out[i],{int(e):c for e,c in p.items()})
    h=0
    for j,b in enumerate(w[:length]):
        if b=='1':
            for i,p in enumerate(a['q']):
                if j+i<length:out[j+i]=plus(out[j+i],{int(e)+h:c for e,c in p.items()})
        h+=int(b)
    return out

def rempoly(a,b):
    a={e:F(c) for e,c in a.items()};b={e:F(c) for e,c in b.items()}
    while a and max(a)>=max(b):
        sh=max(a)-max(b);c=a[max(a)]/b[max(b)]
        for e,v in b.items():a[e+sh]=a.get(e+sh,F(0))-c*v
        a={e:v for e,v in a.items() if v}
    return a

def validate_aux(key,a):
    need(set(a)=={'p','q'},'aux schema')
    need(len(key)==21 and set(key)<={'0','1'},'key')
    need(type(a['p'])==list and type(a['q'])==list and len(a['p'])==len(a['q'])==11,'aux degree')
    g={}
    for p in a['p']+a['q']:
        polycheck(p);pp={int(e):F(c) for e,c in p.items()}
        if pp:
            if not g:g=pp
            else:
                while pp:g,pp=pp,rempoly(g,pp)
    need(g and max(g)==0,'common y factor')
    need(all(not p for p in coeffs(key,a,21)),'zero order')

@lru_cache(maxsize=128)
def source_lift(w):
    s=0;x=0;three=1;power=1
    for ch in w:
        b=int(ch)
        if x%2!=b:s+=power;x+=three
        need(x%2==b,'lift parity')
        if b:x=(3*x+1)//2;three*=3
        else:x//=2
        power*=2
    return s

def evalh(poly,num,den):
    m=max(poly,default=0)
    return sum(c*num**e*den**(m-e) for e,c in poly.items())

def valu(n):
    n=abs(n);need(n!=0,'nonzero')
    v=0
    while n%2==0:v+=1;n//=2
    return v

def check_cert(row,pool):
    fields={'name','bound_power','level','R','P','D','auxiliary_key','leading_order','leading_poly','leading_v2','degree_y','aux_norm','height_cost','height_factor','height_exponent','valuation_loss','prefix_length','word_sha256','source_bits','source_hex_sha256'}
    need(set(row)==fields,'certificate schema')
    need(row['name'] in NAMES,'certificate name')
    for key in fields-{'name','auxiliary_key','leading_poly','word_sha256','source_hex_sha256'}:need(type(row[key])==int,'integer-only field')
    polycheck(row['leading_poly'])
    name=row['name'];k=row['level'];B=row['bound_power']
    need(1<=k<={'switch5':4,'squares5':4,'mixed58':4,'negative_prefix':5,'zero_prefix':5}[name] and B in (8,32,128,512),'finite domain')
    # Directly compose actual finite images, not the generator's count recurrence.
    R=1;im0='0';im1='1';cost=0;factor=1;loss=0
    for j in range(k):
        u,v=rule(name,j);r=len(u)
        D=im1.count('1')-im0.count('1')
        cost+=(2*r-1)*(R+abs(D));factor*=4*r
        loss+=next(t for t in range(r) if u[t]!=v[t])*R
        def composed(s):return ''.join(im0 if ch=='0' else im1 for ch in s)
        im0,im1=composed(u),composed(v);R=len(im0)
    P=im0.count('1');D=im1.count('1')-P
    need((R,P,D,cost,factor,loss)==tuple(row[z] for z in ('R','P','D','height_cost','height_factor','valuation_loss')),'tower')
    w=word(name,k,512);need(w[:21]==row['auxiliary_key'],'tail binding')
    a=pool[w[:21]]
    polys=coeffs(w,a,512)
    yn,yd=(1,3**D) if D>=0 else (3**(-D),1)
    vals=[evalh(p,yn,yd) for p in polys]
    non=[j for j,c in enumerate(vals) if c]
    need(non,'finite nonvanishing')
    j=non[0];num=vals[j];nu=valu(num)
    need(21<=j and nu<R,'leading regime')
    need(row['leading_order']==j and row['leading_v2']==nu,'leading valuation')
    need(row['leading_poly']=={str(e):c for e,c in polys[j].items()},'leading poly')
    dy=max(int(e) for p in a['p']+a['q'] for e in p)
    norm=sum(abs(c) for p in a['p']+a['q'] for c in p.values())
    E=10*R+dy*abs(D)+cost
    need((dy,norm,E)==tuple(row[z] for z in ('degree_y','aux_norm','height_exponent')),'height terms')
    need((1<<(j*R+nu))>3*(1<<B)*norm*factor*3**E,'strict integer inequality')
    N=j*R+nu+loss+1;need(N==row['prefix_length'],'prefix bound')
    actual=word(name,0,N)
    need(hashlib.sha256(actual.encode()).hexdigest()==row['word_sha256'],'literal word')
    s=source_lift(actual)
    need(s>1<<B and s.bit_length()==row['source_bits'],'literal source bound')
    need(hashlib.sha256(hex(s).encode()).hexdigest()==row['source_hex_sha256'],'literal source hash')

def finite_FE():
    count=0
    rules=PATTERNS+(('11','10'),('01','10'),('00','11'),('01','01'))
    def ff(w,x,y):
        z=F(0);factor=F(1)
        for ch in w:
            if ch=='1':z+=factor;factor*=y
            factor*=x
        return z
    for u,v in rules:
        r=len(u);q0=u.count('1');delta=v.count('1')-q0
        for size in range(7):
            for bits in product('01',repeat=size):
                s=''.join(bits);out=''.join((u,v)[int(ch)] for ch in s)
                for x,y in ((F(2),F(1,3)),(F(2),F(3)),(F(4,3),F(1))):
                    X=x**r*y**q0;Y=y**delta;A0=ff(u,x,y);A1=ff(v,x,y)
                    B=(1-X)*A1-(1-X*Y)*A0
                    need((1-X)*ff(out,x,y)==A0*(1-X**size*Y**s.count('1'))+B*ff(s,X,Y),'finite FE')
                    count+=1
    return count

def check_compositions(rows):
    expected=[inds for n in range(5) for inds in product(range(3),repeat=n)]
    need(len(rows)==len(expected),'composition count')
    for row,inds in zip(rows,expected):
        need(set(row)=={'schedule','R','P','D','images_sha256'},'composition schema')
        need(all(type(row[z])==int for z in ('R','P','D')),'composition integer fields')
        need(type(row['schedule'])==list and all(type(t)==int for t in row['schedule']),'composition indices')
        need(row['schedule']==list(inds),'complete schedule order')
        im0='0';im1='1'
        for i in inds:
            u,v=PATTERNS[i]
            def im(w):return ''.join(im0 if b=='0' else im1 for b in w)
            im0,im1=im(u),im(v)
        R=len(im0);P=im0.count('1');D=im1.count('1')-P
        need([row[z] for z in ('R','P','D')]==[R,P,D],'composition data')
        need(3*(P+D)==2*R+2**len(inds),'discrepancy exact')
        need(row['images_sha256']==[hashlib.sha256(s.encode()).hexdigest() for s in (im0,im1)],'composite images')
    # All-prefix lower-discrepancy invariant is checked at local maps,
    # including the stronger condition at an input/output zero.
    for uv in PATTERNS:
        for b,w in enumerate(uv):
            base=4 if b==0 else 0;d=0
            for ch in w:
                need(base+d>=0,'local safety invariant')
                if ch=='0':need(base+d>=2,'zero safety invariant')
                d+=3*int(ch)-2
    return len(rows)

def periodic_controls():
    # Rational fixed-point tail of 1, and pure dilation tail of -1.
    v='10'*2048;need(source_lift(v)==1,'cycle one')
    need(source_lift('1'*4096)==(1<<4096)-1,'minus one residue')
    # Exact formal auxiliary vanishes identically on the periodic control.
    a={'p':[{'0':-1}]+[{}]*10,'q':[{'0':1},{},{'1':-1}]+[{}]*8}
    need(all(not p for p in coeffs(v,a,len(v))),'periodic zero residual')
    # For an arbitrary long initial periodic prefix, finite agreement is
    # not a proof of infinite realization.
    q='10'*2048+'01';need(source_lift(q)>1,'late split control')
    return 4

def flatness_diagnostics():
    total=0
    # Use exactly rational generating functions of ultimately periodic
    # weighted words; every admissible (preperiod,period) with x-degree <=m.
    for m in range(1,6):
        last=m+1+(1<<m);N=4*last+m
        for a in range(m):
            for p in range(1,m-a+1):
                for pre in product('01',repeat=a):
                    for per in product('01',repeat=p):
                        pre=''.join(pre);per=''.join(per);w=(pre+per*(N+1))[:N]
                        for b in (F(1,3),F(3),F(-1)):
                            coeff=[];h=0
                            for bit0 in w:
                                coeff.append(b**h if bit0=='1' else F(0));h+=int(bit0)
                            Q=[F(1)]+[F(0)]*(p-1)+[-b**per.count('1')]
                            P=[-sum(Q[i]*coeff[n-i] for i in range(min(p,n)+1)) for n in range(m+1)]
                            need(all(sum(Q[i]*coeff[n-i] for i in range(p+1))==0 for n in range(m+1,N)),'flat recurrence')
                            seen={};ij=None
                            for t in range(m+1,last+1):
                                state=w[t:t+m]
                                if state in seen:ij=(seen[state],t);break
                                seen[state]=t
                            need(ij is not None,'finite states repeat')
                            i,j=ij;n=N-j
                            need(w[i:i+n]==w[j:j+n],'propagated repeat')
                            need(n-j>=N-2*last,'repeat margin')
                            total+=1
    return total

def validate(data,extra=True):
    schema_guard(data)
    need(set(data)=={'format','status','proves_collatz','auxiliaries','certificates','compositions','flatness_constants','height_gap'},'top schema')
    need(data['format']=='nonstationary-substitution-v1' and data['status']=='VERIFIED_FINITE' and data['proves_collatz'] is False,'scope')
    need(data['flatness_constants']==dict(degree=10,states=1024,last_second_start=1035,test_coefficients=4096,repeat_margin=2016),'flat constants')
    need(data['height_gap']=={'two':2097152,'three':1594323},'height gap')
    for key,a in data['auxiliaries'].items():validate_aux(key,a)
    expected=[(n,b) for n in NAMES for b in (8,32,128,512)]
    need([(c['name'],c['bound_power']) for c in data['certificates']]==expected,'finite certificate domain')
    for c in data['certificates']:check_cert(c,data['auxiliaries'])
    nc=check_compositions(data['compositions'])
    out={'valid':True,'scope':'FINITE_ARITHMETIC_ONLY','infinite_proof_formalized':False,'proves_collatz':False,
         'generator_imported':False,'auxiliary_count':len(data['auxiliaries']),
         'source_exclusion_queries':len(data['certificates']),'composition_schedules':nc,
         'distinct_finite_prefixes':len({(c['name'],c['prefix_length']) for c in data['certificates']})}
    if extra:out.update(functional_identity_checks=finite_FE(),periodic_boundary_checks=periodic_controls(),flatness_cases=flatness_diagnostics())
    return out
def unique_object(items):
    result={}
    for key,value in items:
        need(key not in result,'duplicate JSON key')
        result[key]=value
    return result


def schema_guard(data):
    need(type(data) is dict,'top object')
    for key,expected in [('flatness_constants',dict(degree=10,states=1024,last_second_start=1035,test_coefficients=4096,repeat_margin=2016)),('height_gap',dict(two=2097152,three=1594323))]:
        need(type(data.get(key)) is dict and set(data[key])==set(expected),'constant object')
        need(all(type(data[key][k]) is int and data[key][k]==v for k,v in expected.items()),'typed constants')
    need(type(data.get('auxiliaries')) is dict and len(data['auxiliaries'])==5,'auxiliary catalog scope')
    need(type(data.get('certificates')) is list and len(data['certificates'])==20,'query scope')
    need(type(data.get('compositions')) is list and len(data['compositions'])==121,'composition scope')
    for row in data['certificates']:
        need(type(row) is dict,'certificate object')
        for key in ('word_sha256','source_hex_sha256'):
            s=row.get(key);need(type(s) is str and len(s)==64 and all(c in '0123456789abcdef' for c in s),'digest encoding')


def flatness_witness(w,P,Q,b):
    """Finite generic lemma: reconstruct coefficients and normalized states.

    b is a nonzero rational; the input supplies at least 4096 binary bits.
    P,Q are rational coefficient lists of length at most 11.
    """
    b=F(b);need(b!=0,'nonzero specialization')
    need(len(w)>=4096 and set(w)<={'0','1'},'flatness word')
    need(len(P)<=11 and len(Q)<=11 and any(Q),'flatness degree/nonzero Q')
    P=list(map(F,P))+[F(0)]*(11-len(P));Q=list(map(F,Q))+[F(0)]*(11-len(Q))
    s=next(i for i,c in enumerate(Q) if c)
    h=[0]
    for c in w:h.append(h[-1]+int(c))
    # Divide each coefficient identity by b^h(n); exponents lie in [-10,0].
    for n in range(4096):
        value=P[n]*b**(-h[n]) if n<=10 else F(0)
        for i,c in enumerate(Q):
            j=n-i
            if c and j>=0 and w[j]=='1':value+=c*b**(h[j]-h[n])
        need(value==0,'flat coefficient identity')
    states={};pair=None
    for t in range(11,1036):
        state=tuple(b**(h[t+j]-h[t]) if w[t+j]=='1' else F(0) for j in range(10))
        if state in states:pair=(states[state],t);break
        states[state]=t
    need(pair is not None,'1025 normalized states')
    i,j=pair;n=4096-s-j
    # Explicitly exercise the update with the leading Q_s, not Q_0.
    for t in range(j,j+n-10):
        ell=t+10
        predicted=-sum(Q[s+d]*(b**(h[ell-d]-h[t]) if w[ell-d]=='1' else 0)
                       for d in range(1,11-s))/Q[s]
        actual=b**(h[ell]-h[t]) if w[ell]=='1' else 0
        need(predicted==actual,'shifted-Q recurrence update')
    need(w[i:i+n]==w[j:j+n],'flatness propagated equal bits')
    need(11<=i<j<=1035 and n>=3051 and n-j>=2016,'flatness endpoint bounds')
    return i,j,n


def boundary_regressions(data):
    need(type(data) is dict and set(data)=={'schema_version','flatness','families','uniform_delay','proves_collatz'},'regression schema')
    expected=[]
    for s in range(11):
        pats=[('',p) for p in ('0','1','01','10') if len(p)+s<=10]
        if s==10:pats=[('','0'),('1','0')]
        for pre,period in pats:
            for a,b in ((1,3),(-1,1)):expected.append((pre,period,s,a,b))
    need(type(data['flatness']) is list and len(data['flatness'])==len(expected),'flatness scope')
    for row,(pre,period,s,a,b) in zip(data['flatness'],expected):
        w=(pre+period*4096)[:4096];y=F(a,b)
        Q=[F(0)]*11;Q[s]=1
        if s<10:Q[s+len(period)]=-y**period.count('1')
        cc=[];h=0
        for ch in w[:11]:cc.append(y**h if ch=='1' else 0);h+=int(ch)
        P=[-sum(Q[i]*cc[n-i] for i in range(n+1)) for n in range(11)]
        i,j,n=flatness_witness(w,P,Q,y)
        wanted=dict(pre=pre,period=period,shift=s,b_num=a,b_den=b,i=i,j=j,n=n)
        need(json.dumps(row,sort_keys=True)==json.dumps(wanted,sort_keys=True),'typed flatness witness')
    words={'','1'*64,'0'*64,'10'*32}
    for m in range(1,13):
        for x in ((1<<m)-1,(1<<(3*m))-5):
            out=[]
            for t in range(40):
                b=x&1;out.append(str(b));x=(x*(3 if b else 1)+b)//2
            words.add(''.join(out))
    for n in range(1,4):
        for mask in range(1<<n):words.add(''.join('111' if mask>>j&1 else '110' for j in range(n)))
    for r in range(5):
        for s in range(5):words.add('11101'*r+'1100'*s)
    rows=[dict(word=w,source=source_lift(w)) for w in sorted(words,key=lambda x:(len(x),x))]
    need(json.dumps(data['families'],sort_keys=True)==json.dumps(rows,sort_keys=True),'typed family reconstruction')
    need(type(data['schema_version']) is int and data['schema_version']==1 and data['proves_collatz'] is False,'regression flags')
    delayed=[]
    for k in range(7):
        n=3**k;w=('10'*((n+1)//2))[:n]+'1'
        need(source_lift(w[:n])==1 and source_lift(w)==1+2**n,'late split source formula')
        delayed.append(dict(k=k,match_length=n,word_sha256=hashlib.sha256(w.encode()).hexdigest(),source=1,next_source=1+2**n))
    need(json.dumps(data['uniform_delay'],sort_keys=True)==json.dumps(delayed,sort_keys=True),'uniform delay counterfamily')
    return dict(full_degree_flatness_cases=len(expected),family_words=len(rows),uniform_delay_cases=len(delayed))


def rational_separation_checks():
    pairs=equal=heights=0
    for b in range(1,10,2):
        for a in range(-31,32):
            x=a;nums=[a];bits=[];h=[0];H=abs(a)+b
            for t in range(32):
                bit=x&1;bits.append(str(bit));h.append(h[-1]+bit)
                x=(3*x+b)//2 if bit else x//2;nums.append(x)
            for t in range(25):
                need((abs(nums[t])+b)*2**h[t]<=H*3**h[t],'odd-count rational height');heights+=1
            for i in range(25):
                for j in range(i+1,25):
                    if nums[i]==nums[j]:equal+=1;continue
                    n=0
                    while n<8 and bits[i+n]==bits[j+n]:n+=1
                    d=abs(nums[j]-nums[i]);need(d%(1<<n)==0,'rational parity separation')
                    need((1<<n)<=d and d*2**h[j]<=2*H*3**h[j],'signed rational repeat bound');pairs+=1
    return dict(rational_source_presentations=315,rational_height_checks=heights,rational_distinct_pairs=pairs,rational_equal_pairs=equal)


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--artifact-dir',type=Path,default=BASE/'artifacts')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    def read(name):return json.loads((args.artifact_dir/name).read_text(),object_pairs_hook=unique_object)
    result=validate(read('directive_arithmetic_evidence.json'))
    result.update(boundary_regressions(read('directive_arithmetic_regressions.json')))
    result.update(rational_separation_checks())
    result.update(EXT08_used=False,general_orbit_coverage_proved=False)
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:args.output.write_text(text)
    print(text,end='')


if __name__=='__main__':main()
