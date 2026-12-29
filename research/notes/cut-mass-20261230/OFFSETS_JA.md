# M205–M207　逆像の最大数、距離、遅れの最適指数

2026-12-30。OPEN、独立監査前。proves_collatz=false。[M200](TREES_JA.md) の記号で $\alpha=\log_2 3,\ p=1/\alpha,\ \beta=\log_2(3/2)$ とする。ここでの $\beta$ は M191 の記号とは異なる。以下、対数は底2。上界に必要な確率の結果は [M197](CYLINDERS_JA.md) だけである。

## M205　全ての奇数比率での最大語数

$q+z=d\to\infty,\ q/d\to w$ なら
$$
 \boxed{\lim\frac1d\log\max_y R(q,z;y)
 =\begin{cases}
 H_2(w)-\alpha w&0\le w\le1/3,\\
 (1-w)\beta&1/3\le w\le1.
 \end{cases}} \tag{16}
$$
特に $R(q,z;y)\le(3/2)^z2^{o(q)}$ を $z$ に無関係に使える（有界な $q$ には定数を許す）。上界は (13) で $\theta=\min(w,1/3)$、$w=0$ は二項係数。下界は各語が法 $3^q$ の一つの根に属すため $\binom dq/3^q$。これで前半は一致する。

後半は $q_0=\min(q,\lfloor z/2\rfloor)$ として $(q_0,z)$ で最も多くの語を持つ根 $y_0$ を取る。$a=q-q_0$ とすると、根
$$
 y\equiv -1+3^a 2^{-a}(y_0+1)\pmod {3^q} \tag{17}
$$
で逆に $O$ を $a$ 回進めてから、その全ての語を使える。実際 $O(y)+1=2(y+1)/3$。$a>0$ なら $y\equiv2\bmod3$。従って下界 $\binom{q_0+z}{q_0}/3^{q_0}$ と Stirling で (16)。$w=1$ は一本で足りる。$q\ge\lfloor z/2\rfloor$ の場合、下界は絶対定数倍の $(3/2)^z/\sqrt{1+z}$ 以上である。なお源の単元条件が必要な時は、$y_0\bmod3^{q_0+1}$ の三つの持ち上げで平均して少なくとも $2/3$ を残せる。

## M206　距離に入る始点の数

[M193](../inverse-tails-20261230/RECURSION_JA.md) と同じ
$$
 D_t(u)=2^t3^{-q_t(u)}T^tu-u,\qquad
 \mathcal C(P,r)=\{u\in\mathbb Z_{>0}:0<P-u\le D_t(u),\
               t-q_t(u)\le r\ \text{となる }t\text{ がある}\}
$$
について
$$
 \boxed{K(r)=\sup_P|\mathcal C(P,r)|=(3/2)^{r+o(r)}.} \tag{18}
$$
下界は $q=\lfloor r/2\rfloor,\ z=r$ とし、M205 の最大個数を与える正の根 $v$ の一つを使う。$P=2^{q+r}3^{-q}v$ で各源は $D_{q+r}(u)>0$ によって数えられる（$r\ge2$）。

上界の証明も短く再掲する。$b=\limsup r^{-1}\log K(r)$ は $D_t<2^r$ で有限、下界から正。$P-u<1$ の高々一人以外について $2^h\le P-u<2^{h+1}$ とし、さらに $a=q_h(u)$ で分ける。$h<r,\ h<t$ であり、同じ群は高々 $\binom ha$ 人（長さ $h$ の順パリティ語で法 $2^h$ の類が決まる）。群は多項式個なので、$r\to\infty$ のある列で群の個数の対数を $r$ で割った値が $b$ に近づき、$h/r\to x,\ a/h\to w$ と取れる。$0<b\le xH_2(w)$ より $x>0,\ 0<w<1$。

$v=T^hu,\ P'=3^a2^{-h}P$ とする。$D_h<2^h/3$ と
$D_t=D_h+2^h3^{-a}D_{t-h}(v)$ から
$$
 0<P'-v\le D_{t-h}(v),\qquad v\in\mathcal C(P',r-h+a).
$$
各 $v$ あたり人数は $R(a,h-a;v)$ 以下。従って
$$
 b\le \beta x(1-w)+b(1-x(1-w)).
$$
正の $x(1-w)$ で割れば $b\le\beta$。

**平均は有限式になる。** 各固定整数 $r\ge0$ で
$$
 \lim_{X\to\infty}X^{-1}\int_1^X|\mathcal C(P,r)|\,dP
 =\frac{(3/2)^{r+1}-1}{2}.
$$
一つの $u$ の寄与は偶数手数が $r$ 以内での $D_t$ の最大値（無限なら上限）。右端の切断誤差は合計 $O(2^{2r})$。先頭 $L$ 手で打ち切ると、一様な剰余で計算できる。打ち切り誤差の平均の上極限は $2^r2^{-L}\sum_{h\le r}\binom Lh$ 以下。偶数 $h$、奇数 $a$ の直後が奇数なら加算は $2^{h+a}3^{-a-1}$。確率を掛けて足すと
$$
 \frac16\sum_{h=0}^r\sum_{a\ge0}\binom{h+a}a 3^{-a}
 =\frac16\sum_{h=0}^r(3/2)^{h+1}.
$$
これで平均の式が従う。

## M207　固定した整数のコピーで上限を実現する

$Y=b+2^m$、$b$ は固定正整数。$V_{m,H}$ は $Y$ 未満で $T^mY$ に $m+H$ 手以内に到達する相異なる正整数の個数。[M192](../inverse-tails-20261230/POINT_JA.md) の非反復の仮定の下で、任意の固定 $0<\xi<1/(1-p)$、十分大きい $m$、整数 $0\le H\le\xi m$ に対し
$$
 V_{m,H}\ll_{b,\xi,\varepsilon} 2^{(\kappa+\varepsilon)H},
 \qquad \kappa=(1-p)\beta.
$$
実際 M192 の $u<P$ の群に (18) を適用し、同じ等比和を取る。任意の $\varepsilon>0$ に対し、まず $\beta$ に十分小さい正数を足した指数で $K$ を抑えればよい。

**下界には仮定不要。** $q=\lfloor pH\rfloor+1$ とする。全ての十分大きい $H$ で、正の $m$ の任意の連続する $2\cdot3^{q-1}$ 個の中に
$$
 \boxed{V_{m,H}\gg 2^{\kappa H}/\sqrt H} \tag{19}
$$
となるものがある。しかも $Y$ 自身に $H$ 手以内で着く始点だけでよい。

$b\not\equiv2\bmod3$ なら $d=0$、そうでなければ $d=1$。$t=H-d,\ z=t-q$ とし (17) で $q_0=\lfloor z/2\rfloor<q$。この根 $y$ は法3で2、従って $2^{-d}y-b$ は単元。2の位数から該当区間内で $2^d Y\equiv y\bmod3^q$ とできる。すると $T^t u=2^dY$ の全該当語で
$$
 0<u\le 2^H3^{-q}Y<Y,\qquad T^H u=Y .
$$
M205 の有限下界が (19) になる。非反復の仮定が成立するなら、左端が $H/\xi$ 以上のこのような区間で最大値の指数は一致する。

**無条件での対比。** $Y$ 自身に $H$ 手以内に到達する $u<Y$ の数を $D_H^-(Y)$ とする。$Y\ge2^{H+1}$ なら、$T^tu=Y$ から $2^t3^{-q}Y=u+D_t(u)<Y+2^H$、従って $q>p(t-1)$。M205 の上界を $t,q$ で足せば $D_H^-(Y)\le2^{\kappa H+o(H)}$。よって左端 $m\ge H+1$ の上記の長さの任意の区間で $D_H^-(b+2^m)$ の最大の指数は無条件で $\kappa$。

## What this result does not prove

(19) は指定された一つの時刻や、時刻の短い区間についての下界ではない。上限を実現する時刻が指数的に離れてもよい。訪問者の人数だけで非反復を排除できていない。
