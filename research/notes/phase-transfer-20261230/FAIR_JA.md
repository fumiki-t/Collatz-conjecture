# M324　固定した全ての正整数での重み付き二項分布

2026-12-30。OPEN、独立監査前。proves_collatz=false。

[M320](TYPICAL_JA.md) の $\theta=1/2$ を扱う。各深さでの重みに $3^j$ を掛けている点に注意する。この場合、例外根を全て取り除ける。$T$ は短縮写像、$q_d(x)$ は最初の $d$ 手の奇数入力数。奇数手数の座標上の点質量を $\delta_j$ とし、
$$
 A_d(y)=\sum_{T^d x=y}3^{q_d(x)}2^{-d}\delta_{q_d(x)},\quad
 A_d^*(y)=\sum_{\substack{T^d x=y\\3\nmid x}}3^{q_d(x)}2^{-d}\delta_{q_d(x)}.
$$
$B=(\delta_0+\delta_1)/2$、$B_d=B^{*d}$、$\|\cdot\|_1$ は絶対値和。

全ての固定正整数 $y$ に対し、ある有限の $g(y)\ge0$ が存在して
$$
 \boxed{
 \|A_d(y)-g(y)B_d\|_1+
 \|A_d^*(y)-\tfrac23g(y)B_d\|_1\longrightarrow0.
 } \tag{1}
$$
$g(y)>0$ は $3\nmid y$ と同値。特に根1でも成立する。しかも
$$
 \boxed{\sum_{d\ge0}\bigl(\|A_{d+1}(y)-B*A_d(y)\|_1+
 \|A_d^*(y)-\tfrac23 A_d(y)\|_1\bigr)<\infty.} \tag{2}
$$

### 一つの時刻にしか届かないことを使う

法3で平均0の実関数 $\chi$ を固定して
$$
 M_d^\chi(y)=\sum_{T^d x=y}\chi(x)3^{q_d(x)}2^{-d}\delta_{q_d(x)}
$$
と置く。まず $\sum_d\|M_d^\chi(y)\|_1<\infty$ を示す。

$y$ が周期上にない場合、$2^l\le x<2^{l+1}$ ごとに調べる。$h=\lceil l/2\rceil$ とし、[M309 (A)](SHELL_JA.md) において $T^h x$ とともに $q_h(x)$ を残す。同稿 (C) で $j,s$ と途中の奇数 $u$ を指定すれば $q_h(x)=m+q_{h-j-s}(u)$ も共通なので、同じ証明で
$$
 \sum_{u,j}\left|\sum_{\substack{2^l\le x<2^{l+1}\\
 T^h x=u,\ q_h(x)=j}}\chi(x)\right|\ll_\chi 2^l E_c(2^l)
$$
が成り立つ。小さい $l$ は直接でよい。

一組 $(u,j)$ は $d\ge h$ のうち高々一つの時刻 $d$ にしか $y$ に届かない。また届くとき $q_d(x)$ と $3^{q_d(x)}2^{-d}$ は組内で共通。$y=T^d x\ge3^{q_d(x)}2^{-d}x$ よりこの係数は $y2^{-l}$ 以下。従ってこの区間からの絶対値和は $d\ge h$ の全体で $\ll_\chi y E_c(2^l)$ であり、$l$ について総和できる。$d<h$ なら $2^l\le x\le2^d y$ より該当する $l$ は固定 $y$ に対し有限個しかない。

$y$ が周期上なら、逆向きに周期上を $r$ 手たどってから離れる語と全て周期上の語に分ける。一周 $p$ 手、奇数手数 $q$ なら $3^q2^{-p}<1$ である。順向きのアフィン変換の定数項が正であることによる。従って $r$ 手の係数は $O_y(e^{-c_y r})$。周期から一手で離れる候補は有限個の非周期点であり、その先の $M_{d-r-1}^\chi$ は既に絶対総和できる。添字の平行移動はノルムを変えないので畳み込みの絶対収束が従う。周期に残る一語の寄与も総和できる。

### 二項分布への収束

先頭の順操作で場合分けすると
$$
 A_{d+1}(y)-B*A_d(y)=\tfrac12\delta_1*M_d^{\chi_1}(y),\qquad
 A_d^*(y)-\tfrac23 A_d(y)=M_d^{\chi_2}(y),
$$
$$
 \chi_1(x)=3\mathbf1_{x\equiv2\ (3)}-1,\qquad
 \chi_2(x)=\mathbf1_{3\nmid x}-\tfrac23 .
$$
いずれも法3で平均0。これで (2) が得られた。$D_r=A_r-B*A_{r-1}$（$r\ge1$）、$D_0=\delta_0$ とすると
$$
 A_d(y)=\sum_{r=0}^d B_{d-r}*D_r,\qquad
 g(y)=\sum_{r\ge0}D_r(\mathbb Z).
$$
固定 $r$、$0\le j\le r$ なら $\|B_{d-r}*\delta_j-B_d\|_1\to0$。単峰性から一つずらしたときの差は最大原子の2倍であり、$B_d=B_{d-r}*B_r$ を使えばよい。従って有限の $r$ を先に見て残りを (2) で抑えれば (1) が成立する。$g(y)$ は非負質量の極限である。

### 有限部分での二項分布の差

$0\le j\le r\le d$ で $B_{d-r}*\delta_j$ の $B_d$ に対する質量比は
$$
 W(k)=2^r\frac{(k)_j(d-k)_{r-j}}{(d)_r}\qquad(0\le k\le d)
$$
である。$(a)_b=a(a-1)\cdots(a-b+1)$、$(a)_0=1$。正の範囲で隣接比 $W(k+1)/W(k)$ と1の大小は $j(d+1)-r(k+1)$ の符号で決まる。従って $I=\{k:W(k)>1\}$ は空または一つの区間で、
$$
 \Delta(d,r,j)=\|B_{d-r}*\delta_j-B_d\|_1
 =2^{1-d}\sum_{k\in I}\left(2^r\binom{d-r}{k-j}-\binom dk\right).
$$
これにより $\|A_d-g(y)B_d\|_1$ は
$$
 \sum_{r\le d}\sum_j|D_r(\{j\})|\Delta(d,r,j)
 +\sum_{r>d}\|D_r\|_1
$$
以下。有限部分は整数演算で計算できる。後半の尾が速く減るとは限らない。

### 正値と到達集合

$y$ が非周期点なら
$$
 c_*y\kappa\,d(F_y)\le g(y)\le y\kappa\,d(F_y),
 \qquad F_y=\{x:\exists d\ge0,\ T^d x=y\}
$$
が絶対定数 $c_*>0$ で成立する。実際、到達まで点が反復しないので [M236 (11) の証明](../ordinary-traces-20261230/TREE_JA.md) の奇数点の逆数和評価が使える。従って
$$
 \frac{3^{q_d(x)}2^{-d}x}{y}=
 \prod_{\substack{0\le i<d\\T^i x\ {\rm odd}}}
 \left(1+\frac1{3T^i x}\right)^{-1}\in[c_*,1].
$$
これを足して [M311 (3)](FLOW_JA.md) を用いる。$3\nmid y$ なら M236 (12) により正である。$3\mid y$ では全て倍加の一語しかなく $g(y)=0$。

周期上の $y$ は単元である。$y=2^j b$、$b$ は奇数とする。$j+1\le e\le j+6$ に $(2^e b-1)/3$ が正整数かつ単元になるものが二つあり、いずれも $y$ に到達する。一方は必ず非周期点なので、その点から $y$ までの固定の係数と、その点での正の極限の積が $g(y)$ の正の下界になる。

## What this result does not prove

重み $3^j2^{-d}$ をすべての語で同じ $(3/4)^d$ に置き換えると法3で平均0となるだけでは上の一様な係数上界が出ない。従って Applegate–Lagarias の Conjecture C# の全根での定数、根1での無重みの葉数の正規化極限、コラッツ予想そのものの証明ではない。
