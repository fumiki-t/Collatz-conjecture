# M707　中偏差の係数から動く始点の上昇の遅れを読む

2027-01-01。一般証明候補、独立数学監査前。H72 は OPEN。proves_collatz=false。

[M693–696](FINITE_JA.md) の全員版の記号を使う。$\log$ は底2、$\ln$ は自然対数。$\omega=\alpha\sqrt{2/\mu^3}$。$1/2<\delta<1$ を固定し、$u_m=m^\delta,\ R_m=u_m^2/m=m^{2\delta-1}$ とする。[M683](../local-sums-20270101/SPEED_JA.md) は固定した通常整数と平方根尺度を扱った。ここでは始点を $2^{O(R_m)}$ まで動かす。

## 前稿から使う二つの入力

**上界。** [M703](ROOT_JA.md) の出力 $Z=T^\tau v$ を $v\in[2^m,2^{m+1})$ の一様整数に対して使う。出力の全候補を $\mathcal D$ とすると、ある $c_0>0$ で
$$
 \Pr(Z=z)\ll 1/z,\qquad \sum_{z\in\mathcal D} z^{-1+c_0}<\infty .
$$
また任意の固定 $c>0$ で
$$
 \Pr(Z=z,\ \tau\le\beta m-cu_m)
 \le C z^{-1+c_0/2}
       \exp\left[-\left(\frac{c^2}{2\omega^2}+o(1)\right)R_m\right].   \tag{S1}
$$
$z^{-1+o(1)}$ の損失を $c_0/2$ まで許した。さらに任意の固定 $\varepsilon>0$ で $\tau>\beta m+\varepsilon m$ の確率は $m$ について指数的に小さい。

**指定値への早着下界。** [M704](RECORD_JA.md) を使う。$H_0\asymp2^m$、$3\nmid y$、$\log(y+1)=O(R_m)$ とし $h=\log(H_0/y)$ とする。固定した $1/2<\xi<1,\ c>0$ に対して、$\xi H_0<x<H_0$、$t\le\beta h-cu_m$、$T^t x=y$、$2y\le T^i x<x$ ($1\le i<t$) を満たす始点の個数を $P$ とすると
$$
 \liminf_m R_m^{-1}\ln(P y/H_0)\ge-\frac{c^2}{2\omega^2}.                \tag{S2}
$$
ここで $H_0,y$ は各 $m$ で選び直してよい。$h\sim m$ なので $cu_m$ を $(c+\epsilon)h^\delta$ に強めた評価から $\epsilon\downarrow0$ でもよい。

## 結論

$b>0$ とする。$H(j,y)=\log T^j y$ とし、$j,y$ は正整数とする。空集合の下限は $+\infty$ とする。
$$
 \begin{aligned}
 E_{b,\delta}
  &=\inf_{K\ge1}\lim_{N\to\infty}
       \inf_{\substack{H(j,y)\ge N\\ \log(y+1)\le K H(j,y)^{2\delta-1}}}
             \frac{j-bH(j,y)}{H(j,y)^\delta},\\
 V_b(k)&=\liminf_{m\to\infty}
 \frac{-\ln C_m((\beta+b)m-ku_m)}{R_m}.
 \end{aligned}
$$
[M694–695 (T2) と (T4)](FINITE_JA.md) では同じ尺度に定数倍までしか戻れない。(S1) と (S2) の下では拡張実数で
$$
 \boxed{ E_{b,\delta}=\lim_{k\to+\infty}
                   \big[\omega\sqrt{2V_b(k)}-k\big]. }                  \tag{S3}
$$
先に各 $k$ を固定して $m\to\infty$ とする。

**人数の上界。** 実数 $a<E_{b,\delta}$ を取り $k+a>0$ とする。任意の固定 $B>0$ に対し、$\log(y+1)\le B R_m$ かつ $T^j y>2^m$ なら、十分大きい $m$ で $j\ge bm+a u_m$。実際、$\log(y+1)\le B H(j,y)^{2\delta-1}$ であり、$bH+aH^\delta$ は大きい $H$ で単調増加である。

[M694 (T3)](FINITE_JA.md) と同じ乗数の評価を使う。十分小さい固定 $\varepsilon>0$ について、$\tau\le\beta m+\varepsilon m$ かつ $\lfloor\beta m\rfloor$ までの奇数入力数の半数からの最大偏差が $\varepsilon m$ 以下なら、$m/2\le i\le\tau$ では $T^i v\le2^m$。両条件の例外は上の入力と [M284](../critical-moments-20261230/PATH_JA.md) により指数的に小さい。指定された親へ $m/2$ 手以内に集まる人の割合も $\le2^{1-m/2}$ である。

$\log(Z+1)> B R_m$ の確率は $\ll 2^{-c_0 B R_m}$ なので $B$ を大きく取ってよい。残りで期限に間に合うには $j=t(v)-\tau\ge bm+a u_m$ であり、$\tau\le\beta m-(k+a)u_m$ が必要である。(S1) を足すと
$$
 V_b(k)\ge (k+a)^2/(2\omega^2).
$$

**人数の下界。** 実数 $a>E_{b,\delta}$ を取る。ある $K$ で $H\to\infty$ の列に沿って
$$
 j\le bH+aH^\delta,\qquad \log(y+1)\le K H^{2\delta-1} .
$$
最大倍率から $H\asymp j$。初めの奇数入力を通った直後から数えることで、始点を単元にできる。終点は同じ、手数は減り、始点の対数の増加は高々1。以下 $j$ は短縮後の手数とし、なお $H\asymp j$。

M695 と同様に、対数の記録増分が $1/(2b)$ 以上である最後の $i\le j$ を取り、$r=\log T^i y$ と置く。$r\ge H-j/(2b)\ge H/3$。一方 $r=O(H)$。$H\ge r$ なら
$$
 i\le j-2b(H-r)\le br+a r^\delta,
$$
最後は $|H^\delta-r^\delta|\le\delta r^{\delta-1}(H-r)$ による。$H<r$ なら $bH+aH^\delta$ の単調性から同じ上界が従う。M695 のように直前の記録以上かつ $2^r$ 未満の一つの倍区間部分に、固定の $\xi$ で $[\xi H_0,H_0)$ を取れる。$m$ をその倍区間の指数とすれば $m=r+O(1)$、$i\le bm+a u_m+O_{a,b}(1)$ である。特に $\ln y\le C_a R_m$ で、$C_a$ は $k$ に依存しない。

$k+a>0$ として任意の固定 $\epsilon>0$ に対し (S2) を $c=k+a+\epsilon$ で用いる。$h\le m+1$ より該当する全員で $t+i\le(\beta+b)m-ku_m$。$T^i y$ が最初の超過値で共通なので、$m$ の部分列での下界と $\epsilon\downarrow0$ から
$$
 V_b(k)\le (k+a)^2/(2\omega^2)+C_a.
$$
$k\to\infty$ のとき根号の外では $C_a$ の影響は消える。両側の任意の $a$ により (S3) が成立する。$E_{b,\delta}=\pm\infty$ では該当する片側だけでよい。

## $R_m$ より小さな桁数からの上昇を区別する

次に
$$
 E^0_{b,\delta}=\lim_{K\downarrow0}\lim_{N\to\infty}
       \inf_{\substack{H(j,y)\ge N\\ \log(y+1)\le K H(j,y)^{2\delta-1}}}
             \frac{j-bH(j,y)}{H(j,y)^\delta}
$$
と置く。二つの極限は単調性により存在し $E^0_{b,\delta}\ge E_{b,\delta}$。以下 $E^0,E$ と略す。実数 $k$ ごとに
$$
 \boxed{ V_b(k)=0\quad\Longleftrightarrow\quad E^0\le-k . }            \tag{S4}
$$
この部分には (S1),(S2) とも不要である。

実際、左辺なら $A_m((\beta+b)m-ku_m)=o(R_m)$ の部分列がある。M694 (T2) から $H=\log T^j y>m$ かつ
$$
 \log(y+1)=o(R_m),\qquad j\le bm-ku_m+o(u_m).
$$
$bH-kH^\delta$ の単調性を使うと $E^0\le-k$ となる。逆に右辺なら、$K\downarrow0$ と対角選択して $H\to\infty$ に沿い
$$
 \log(y+1)=o(H^{2\delta-1}),\qquad j\le bH-kH^\delta+o(H^\delta)
$$
となる列が取れる。先ほどの最後の大きい記録増分を使う議論で、$m\asymp H$、$i\le bm-ku_m+o(u_m)$、$\log(y+1)=o(R_m)$ の共通の親と区間を得る。[M693 (T1)](FINITE_JA.md) の狭い区間版を $s=(\beta h+i-(\beta+b)m+ku_m)_+=o(u_m)$ で使うと、$1+s^2/h=o(R_m)$ だから $V_b(k)=0$。

さらに $E$ が有限の実数で $k+E>0$ なら
$$
 \boxed{ V_b(k)\ge\frac{(k+E)^2}{2\omega^2},\quad
         \text{等号成立}\quad\Longleftrightarrow\quad E^0=E . }         \tag{S5}
$$
下界は (S3) の人数上界の証明で $a\uparrow E$ とする。$E^0=E$ なら対角選択により任意の $a>E$ で人数下界の証明に $\ln y=o(R_m)$ の列を使える。よって $C_a$ を0にでき、$a\downarrow E$ として等号を得る。

逆に $E^0>E$ なら、ある $\eta>0$ があり、十分大きい $H$ で $\log(y+1)\le\eta H^{2\delta-1}$ なら $j\ge bH+(E+\eta)H^\delta$。人数の上界を二群に分ける。例外と $\log(Z+1)>B R_m$ は従来通り捨てる。

* $\log(Z+1)\le\eta R_m$ なら、(S1) の $c=k+E+\eta$ が使える。
* $\eta R_m<\log(Z+1)\le B R_m$ なら $j\ge bm+(E-\epsilon)u_m$ なので、任意の固定 $0<\epsilon<k+E$ で $c=k+E-\epsilon$ が使える。さらに (S1) の右辺を足すとき $\sum_{z+1>2^{\eta R_m},\ z\in\mathcal D}z^{-1+c_0/2}\ll 2^{-c_0\eta R_m/2}$ が掛かる。

$\epsilon$ を十分小さく、$B$ を十分大きくすれば、両群とも $V_b(k)$ の下界は $(k+E)^2/(2\omega^2)$ を厳密に超える。

## 最大倍率の境界での等号条件

$a_0=\log(3/2),\ b=1/a_0$ とする。$j-bH\ge-b\log(y+1)$ なので $E\ge0$。$E=+\infty$ なら人数の上界で $a$ を任意に大きくできる。従って任意の固定 $k\ge0$ で
$$
 V_b(k)\ge k^2/(2\omega^2).
$$
しかも、次の三つは同値である。

1. ある $k\ge0$ で等号。
2. 全ての $k\ge0$ で等号。
3. $j\to\infty$ とともに動いてよい始点 $y$ がある列で
$$
 \log(y+1)=o(j^{2\delta-1}),\qquad
 \#\{0\le l<j:T^l y\text{ が偶数}\}=o(j^\delta).                         \tag{S6}
$$

(S4),(S5) により最初の二つはそれぞれ $E^0=0$ と同値。$\log(Tx+1)-\log(x+1)$ は奇数では $a_0$、正の偶数では $[-1,-a_0]$ に入る。よって全て奇数としたときからの損失は、偶数の回数に $2a_0$ と $1+a_0$ を掛けた値の間にある。終点での $\log(T^j y+1)-H$ は高々1。(S6) なら $H\sim a_0 j$ で $j-bH=o(H^\delta)$。逆に $E^0=0$ なら (S4) の対角選択で $j-bH=o(H^\delta)$、$\log(y+1)=o(H^{2\delta-1})$ の列を取れる。ここでも $H\sim a_0 j$ となり、偶数の回数の上界が従う。特に $V_b(0)=0$ と (S6) の同値性だけなら鋭い係数は必要ない。

## What this result does not prove

(S3) は小さい始点からの上昇の二次項を人数から復元する。$E_{b,\delta}$ の値そのものは特定しておらず、正速度の上昇も遅い逃走も非自明周期も排除していない。
