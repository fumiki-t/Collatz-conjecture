# M275　右側の不足から最大の上指数を求める

2026-12-30。OPEN、独立監査前。proves_collatz=false。[M271](PARITY_JA.md) と [M274](FASTCLOCK_JA.md) の記号を使う。$T$ は短縮写像、$F$ は標準正規分布関数、$\mu=2-\log_2 3$。$x$ は $[(4/3)^n,2(4/3)^n)$ の整数から一様に選ぶ。
$$
 Z_n=\frac{q_{2n}(x)-n}{\sqrt{n/2}},\qquad
 D(a)=F(a)-\liminf_{n\to\infty}\Pr(Z_n\le a)\quad(a>0).
$$
正の通常整数にわたって
$$
 \lambda(z)=\limsup_{j\to\infty}j^{-1}\log_2 T^j z,\qquad
 \lambda_*=\sup_{z\ge1}\lambda(z).
$$
合流する二人では一度合流した後の時間差が一定なので $\lambda$ は等しい。$0\le\lambda_*\le\log_2(3/2)$。上界は $T(x)+1\le3(x+1)/2$ から明らかである。

$\lambda_*=0$ なら全ての $D(a)$ は0。$\lambda_*>0$ なら全ての $D(a)$ が正で
$$
 \boxed{\lim_{a\to\infty}\frac{-\ln D(a)}{a^2}
       =\frac{\mu^2}{8\lambda_*^2}.} \tag{51}
$$
ここでは $n\to\infty$ を各 $a$ で先に取る。最大の指数を達成する軌道の存在を仮定しない。

## 上界

$h_n=\sqrt{n/2}$、$r_n=2\alpha h_n/\mu$ とする。固定した非周期の奇数単元 $z$ に着く $E_z$ の中で、$\tau$ をそこまでの短縮手数、$N$ を奇数手数、$V=(\mu/2)(N-n)/h_n$ とする。$V$ は標準正規へ収束。M274 の計算を次の形で使う。
* $\tau>2n$ なら $Z_n=V+o_{\Pr}(1)$。誤差は $E_z$ の中の当該部分で確率的に消える。
* $\tau\le2n$ で $z$ が逃走類なら
$$
 j=2n-\tau=-r_nV+O_z(1),\qquad
 Z_n=\frac2{\mu r_n}\log_2 T^j z+O_z(1/r_n).
$$
* $\tau\le2n$ で $z$ が周期に着くときは $Z_n\le o(1)$。有限な過渡区間の後は周期内で $1-\alpha p_C>0$ だからである。

$\lambda_*<b$ なら $\log_2 T^jz\le b j+O_{z,b}(1)$。従って $Z_n>a$ となり得るのは、前半の元々の $V>a$ の部分に加え、逃走類で $V\le-a\mu/(2b)+o(1)$ の部分だけである。確率0となる境界は省いた。M262 の有限分割で足し、未被覆の質量を0に送り、$b\downarrow\lambda_*$ とすれば
$$
 0\le D(a)\le d_{\rm esc}\,F\!\left(-\frac{\mu a}{2\lambda_*}\right),
 \qquad d_{\rm esc}=\sum_{C\in\mathcal E}d(C).
$$
$\lambda_*=0$ では上界は0と読む。

## 一つの速い軌道からの下界

$0<b<b'<\lambda_*$ を固定し、$\lambda(z)>b'$ となる固定奇数単元を一つ選ぶ。$\log_2 T^{j_l}z>b'j_l$ となる $j_l\to\infty$ がある。任意の固定 $a>0$ に対し $u=\mu a/(2b)$ と置く。$r_n$ が増加し、隣り合う差が0に行くことから $j_l/r_{n_l}\to u$ となる $n_l$ を選べる。一手での対数変化は絶対値1以下である。従って $0<\delta<(b'-b)/2$ とすれば
$$
 -(1+\delta)u<V<-u
 \quad\Longrightarrow\quad
 \log_2 T^jz\ \ge (b'-\delta-o(1))u r_{n_l}
 \quad\Longrightarrow\quad Z_{n_l}>a
$$
が $E_z$ 上で十分大きな $l$ について成立する。右に来る通常の $V>a$ の寄与にこの質量を足せる。実際、M262 で有限個の樹を選び、$E_z$ と交わる各樹は $E_z$ と包含関係にある。$E_z$ を含む樹があれば、その根への時刻は $E_z$ 上では $\tau$ との固定差しかないので、上の事象はその根をまだ通っていない部分とは重ならない。逆に $E_z$ に真に含まれる樹ならその根を先に通っている。よって
$$
 D(a)\ge d_z\,[F(-u)-F(-(1+\delta)u)]>0.
$$
$z,d_z,b,b',\delta$ は $a$ に依存しない。正規尾の対数漸近 $\ln F(-u)\sim-u^2/2$ は密度の積分を $[u,u+1/u]$ で下から、$t/u$ 倍で上から評価すればよい。二つの確率評価から (51) の下極限は $\mu^2/(8\lambda_*^2)$ 以上、上極限は $\mu^2/(8b^2)$ 以下。$b\uparrow\lambda_*$ で結論。

## What this result does not prove

$D(a)$ を独立な手段で0と示したわけではない。非周期でも $\lambda(z)=0$ はここでは排除できない。有限の $n$ での最大上昇率を (51) の $\lambda_*$ に代入することもできない。
