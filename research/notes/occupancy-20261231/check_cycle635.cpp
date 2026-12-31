// g++ -O3 -std=c++17 check_cycle635.cpp -lgmpxx -lgmp -o /tmp/check_cycle635
#include <gmpxx.h>
#include <stdexcept>
#include <iostream>
#include <algorithm>
using Z=mpz_class;
using namespace std;
static void require(bool b){if(!b)throw runtime_error("failed certificate");}
static long bits(const Z&x){return mpz_sizeinbase(x.get_mpz_t(),2);}
// P/(Q w)=sum_{a<=j<b} z^{-2(j-a)} /(2j+1), w=z^{2(b-a)}.
struct Sum{Z p,q,w;};
static Sum segment(long a,long b,long z){
 if(b-a==1)return {z*z,2*a+1,z*z};
 long m=(a+b)/2;
 auto l=segment(a,m,z),r=segment(m,b,z);
 // combine with a single power for the denominator
 return {l.p*r.q*r.w+r.p*l.q,l.q*r.q,l.w*r.w};
}
static Z approx(long n,long z,long h){
 long last=n/h+8;
 auto f=segment(0,last,z);
 return (f.p<<n)/(f.q*f.w*z);
}
struct Mat{
 Z a=1,b=0,c=0,d=1;
 Mat operator*(const Mat&w)const{return {a*w.a+b*w.c,a*w.b+b*w.d,c*w.a+d*w.c,c*w.b+d*w.d};}
};
static Mat reduce(Z x,Z y,long k){
 if(k<=0||y==0)return {};
 long shift=bits(x)-2*k-160;
 if(shift>0){x>>=shift;y>>=shift;}
 long stop=bits(x)-k;
 Mat p;
 if(k>512){
  p=reduce(x,y,k/2);
  Z a=p.a*x+p.b*y, b=p.c*x+p.d*y;
  require(a>=b&&b>0);
  if(bits(b)<=stop)return p;
  Z q=a/b;
  Z u=a-q*b;
  Mat m=Mat{0,1,1,-q}*p;
  return reduce(b,u,bits(b)-stop)*m;
 }
 while(y>0&&bits(y)>stop){
  Z q=x/y;
  x-=q*y;swap(x,y);p.a-=q*p.c;p.b-=q*p.d;swap(p.a,p.c);swap(p.b,p.d);
 }
 return p;
}
int main(){
 const long T=8388608, N=3*T+2048;
 Z L=approx(N+16,7,5),M=approx(N+16,17,8);
 // 2^(N+16) times atanh(1/z) lies in [floor_part,floor_part+2].
 Z X=((3*L+2*M)<<N)/(2*(L+2)+M+2);
 require(((3*(L+2)+2*(M+2))<<N)<(X+2)*(2*L+M));
 cout<<"floor precision "<<N<<endl;
 // For 2^j <= r < 2^u force |p/r-alpha| > 500000/r^3.
 for(long j=65536;j<T;){
  long u=min(T,j*4/3);
  const long n=2*u+1600;
  Z x=X>>(N-n),y=Z(1)<<n;
  auto m=reduce(x,y,u+100);
  Z b=abs(m.c),a=abs(m.d);
  require(gcd(a,b)==1&&bits(b)>u&&bits(b)<=2*j-21);
  // |b alpha-a| < 2^(-u-1)
  require(abs(b*x-a*y)+2*b<(Z(1)<<(n-u-1)));
  cout<<j<<' '<<u<<' '<<bits(b)<<endl;j=u;
 }
}
