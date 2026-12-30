# M485　人数の超過量を使って尾の定数を決める

2026-12-31。一般証明案、OPEN。独立数学監査前。proves_collatz=false。

$\pi$ は $\mathbb Z_3$ 全体の一様確率、$\rho$ は [M229–M230](../visitor-moments-20261230/MIXING_JA.md) のシラキュース分布の $\pi$ に対する密度とする。単元群だけで規格化しない。実際の有限グラフに対応する模型の人数分布は [M470–M471](../merger-loss-20261230/TAIL_JA.md) の $D_r(A)$ である。

## 設定と結論

実数位置の上限は1、人数を数える範囲の上限は $1/A$、$A\ge1$ を固定する。実数位置と三進根 $(s,a)$ からの二つの逆操作を
$$
 (s,a)\mapsto(2s,2a),\qquad
 (s,a)\mapsto(2s/3,(2a-1)/3)\quad(a\equiv2\bmod3)
$$
とする。全ての操作後の実数位置は1以下に限る。三進根から出る異なる語を数え、同じ座標が現れても別の頂点として扱う。

$0<s\le1$ にある根から見た木において、根を含め実数位置が $1/A$ 以下の頂点数を $M_A(s,a)$ と書く。$s>1$ のとき便宜上 $M_A(s,a)=0$ とする。外の根 $(y,\xi),\ 1<y\le3/2$ からは、最初の逆操作で1以下へ入り、以後その内側にある木を考え、そのうち $1/A$ 以下の頂点数を $N_A(y,\xi)$ とする。外の根は含めない。M471 (12) で $t=Ay$ とすれば
$$
 D_r(A)=A\int_1^{3/2}\pi\{N_A(y,\cdot)\ge r\}\,dy.
$$

公平な独立ビットの最初の $j$ 手での1の個数を $q_j$ とし、
$$
 H=\sup_{j\ge0}3^{q_j}2^{-j},\qquad
 c_A=\frac{\mathbb E\min(1/A,1/H)}{\ln2-(\ln3)/2},\qquad
 d_+=\tfrac34\ln3-\ln2.
$$
ここで使う木の入力は、$\pi$ のほとんど全ての $a$ での
$$
 \lim_{s\downarrow0}sM_A(s,a)=c_A\rho(a),\qquad
 sM_A(s,a)\le C\big(\rho(a)+s(1+|\ln s|)\big)\quad(0<s\le1) .\tag{1}
$$
この二式はそれぞれ [M480](LOW_JA.md) と [M481](POINT_JA.md) による。上界は $M_A\le M_1$ で十分。これ以外に、極限の定数の存在や木全体の最小位置の分布は仮定しない。

三進の二つの枝の寄与を
$$
 U(a)=\tfrac12\rho(2a),\qquad
 V(a)=\tfrac32\mathbf1_{a\equiv2\bmod3}\rho((2a-1)/3),\qquad
 J=\int UV\,d\pi
$$
と書く。第二の枝が使えないときは項全体を0とする。すると [M469 (7)](../merger-loss-20261230/CAP_JA.md) の定数 $\gamma$ に対し
$$
 \boxed{\lim_{r\to\infty}r^2D_r(A)= A\gamma c_A^2 J
     = A\gamma c_A^2 d_+\kappa_\rho,\qquad
 0<\kappa_\rho=\lim_{t\to\infty}t^2\pi\{\rho>t\}<\infty .} \tag{2}
$$
$\rho$ 自身の尾とその相互作用積分による表示は [Lyapunov Weaver, rStation 146 v1, §8, (25)](https://rstation.ai/problems/collatz/papers/146/v1) に既にある。以下はこの密度の尾の値と、上限付きの木の**人数の尾の値**とを結ぶ。比較の際は、幾何ギャップ一個と偶奇一手の平均増分を区別する。

## 二枝の積の可積分性

$\rho=U+V$ が $\pi$ ほとんど至る所で成り立つ。実際、M230 の確率変数 $Z$ の公平ビット列の一文字目を開けば、残りの同分布変数 $Z'$ を用いて $Z'/2$ と $(1+3Z')/2$ の等確率混合となる。後者は法3で2の円柱に入る。

$H$ は M230 の最大値と等しい。乗数が増えるのは奇数操作だけだからである。M230 (4) の高さ制限付き密度 $\sigma_L$ は $\int \sigma_L^3\,d\pi\ll L$ を満たす。非負マルチンゲール $3^{q_j}2^{-j}$ より $\Pr(H>L)\le1/L$。従って $t\ge1$ について
$$
 \pi(\rho>t)\le (2/t)^3\int\sigma_t^3\,d\pi+
 (2/t)\int(\rho-\sigma_t)\,d\pi\ll t^{-2}.
$$
$1<p<2$ で $m(p)=2^{-p}+3^{p-1}2^{-p}$ と置く。枝ごとの変数変換で
$$
 \int\big[(U+V)^p-U^p-V^p\big]\,d\pi=(1-m(p))\int\rho^p\,d\pi.
$$
$m(1)=m(2)=1$、真の凸性により $m(p)<1$ で、$m'(2)=d_+$。右辺は $p\uparrow2$ で有界である。実際、密度の尾の上界を積分すると $\int\rho^p\,d\pi\ll(2-p)^{-1}$。左辺の被積分関数は非負なので Fatou の補題から $J<\infty$。もし $J=0$ なら $UV=0$ がほとんど至る所で成立し、左辺は常に0になる。$\int\rho\,d\pi=1$ と $m(p)<1$ に矛盾するので $J>0$。

## 超過量を木の各点で足す

$R>0,\ h_R(x)=(x-R)_+$ とし、$s\le1$ にある頂点の下の人数を
$$
 L_0=M_A(2s,2a),\quad
 L_1=\mathbf1_{a\equiv2\bmod3}M_A(2s/3,(2a-1)/3),\quad
 e_s=\mathbf1_{s\le1/A}
$$
と書く。$M_A(s,a)=e_s+L_0+L_1$。各頂点で
$$
 G_R(s,a)=h_R(e_s+L_0+L_1)-h_R(L_0)-h_R(L_1)\ge0
$$
を取る。外の根には最初の子が高々一つしかないから、内側の全頂点上で $G_R$ を足すと、隣り合う項が消えて $h_R(N_A)$ がちょうど残る。木自体がほとんど至る所で有限であることは M470 の $A=1$ の一乗積分からも従う。

内側の頂点を一つ指し、外の根までの語の長さを $l$、奇数回数を $q$ とする。$g=3^q/2^l$ として $y=gs$、終点の三進変数は $\xi=ga+\beta$ である。逆語が合法な円柱の確率は $3^{-q}$、その中で $a$ は三進一様。従ってこの語による変数変換では $dy\,d\pi(\xi)=2^{-l}\,ds\,d\pi(a)$。内側の頂点から順に読めば、位置 $s$ から初めて1を超すまでの語をちょうど一回ずつ足す。超過位置は必ず $3/2$ 以下。全て非負なので和と積分を交換して
$$
 \int_1^{3/2}\int h_R(N_A)\,d\pi\,dy
 =\int_0^1 P(s)\int G_R(s,a)\,d\pi(a)\,ds,\qquad P(s)=\Pr(H>1/s).
 \tag{3}
$$
この変数変換では各頂点からの二つの下位の木の独立性を使っていない。

## 積分の極限

$P(s)/s\le1$、$s\downarrow0$ で $P(s)/s\to\gamma$。$t=Rs$ として (3) の右辺を $R$ 倍すると
$$
 \int_0^R \frac{P(s)}s\int
 \left[(s e_s+sL_0+sL_1-t)_+-(sL_0-t)_+-(sL_1-t)_+\right]d\pi\,dt.
 \tag{4}
$$
固定 $t>0$ で (1) から $sL_0\to c_A U,\ sL_1\to c_A V$。三進引数の変換で零集合の逆像は各枝で零集合である。

$x,y\ge0$ について
$$
 Q_t(x,y)=(x+y-t)_+-(x-t)_+-(y-t)_+
$$
は非負で、それぞれの引数について非減少。例えば $x$ を増やすと第一項の増加は第二項以上になる。さらに
$$
 \int_0^\infty Q_t(x,y)\,dt=\tfrac12[(x+y)^2-x^2-y^2]=xy.
$$
(1) より $sL_0\le U'=C'(1+U),\ sL_1\le V'=C'(1+V)$。よって (4) の角括弧は
$$
 Q_t(U',V')+\mathbf1_{t\le 1+U'+V'}
$$
以下である。後半は $s e_s$ が加わることによる増加分である。この上界は $J<\infty$ と一乗の可積分性により $dt\,d\pi$ で可積分。$t>R$ を0とすれば優収束により
$$
 \lim_{R\to\infty}R\int_1^{3/2}\int h_R(N_A)\,d\pi\,dy
 =\gamma\int\int_0^\infty Q_t(c_AU,c_AV)\,dt\,d\pi=\gamma c_A^2 J. \tag{5}
$$
$R$ を整数として左の積分に $A$ を掛けると $S_R=\sum_{j>R}D_j(A)$ である。$S_R\sim K/R$、$K=A\gamma c_A^2J>0$。固定 $0<\epsilon<1$ に対し、$D_j$ は非増加なので
$$
 \frac{S_R-S_{\lfloor(1+\epsilon)R\rfloor}}{\lfloor(1+\epsilon)R\rfloor-R}
 \le D_R(A)
 \le \frac{S_{\lfloor(1-\epsilon)R\rfloor}-S_R}{R-\lfloor(1-\epsilon)R\rfloor}.
$$
$R^2$ を掛けた両端の極限はそれぞれ $K/(1+\epsilon), K/(1-\epsilon)$。$\epsilon\downarrow0$ で (2) の第一の等式が出る。


## 三進密度の既知の尾定数との照合

M469 (8) の二文字の更新計算で、rStation 146 v1 §8 の議論を同じ一手の単位に直す。$f(x)=e^{2x}\pi\{\rho>e^x\}$、
$$
 g(x)=e^{2x}\left(\pi\{\rho>e^x\}-\pi\{U>e^x\}-\pi\{V>e^x\}\right)
$$
とすると、変数変換により
$$
 f(x)=g(x)+\tfrac14 f(x+\ln2)+\tfrac34 f(x-\ln(3/2)).
$$
$f$ は有界で $x\to-\infty$ で0になる。$g$ の三つの指示関数の差を一つの $a$ で見る。$t=e^x$ とすれば、この差は $0<t<\min(U,V)$ では $-1$、$\max(U,V)\le t<U+V$ で $1$、ほかでは0（端点の値は積分に影響しない）。$t\,dt$ で積分すると $UV$、絶対値を積分しても $UV+\min(U,V)^2\le2UV$。よって $g\in L^1(\mathbb R)$、$\int g=J$。

$\eta>0$ について $\bar g(x)=\eta^{-1}\int_0^\eta g(x+t)\,dt$、$\bar f$ も同様とする。$\bar g$ は連続で、各単位区間の絶対値の上限の和は $\eta^{-1}$ と固定の重複度と $\|g\|_1$ の積以下。上の等式を平均して反復し、M469 と同じ奇数確率 $3/4$ の正の平均の歩行 $S_j$ で
$$
 \bar f(x)=\sum_{j\ge0}\mathbb E_+\bar g(x-S_j)
 \longrightarrow \frac{J}{d_+}.
$$
反復の残りは正の平均と有界収束で消える。和には M469 (8) を有界区間で使い、外側は同稿の位置に一様な単位区間訪問数の上界で切れる。最後に尾の確率が非増加なので
$$
 e^{-2\eta}\bar f(x)\le f(x)\le e^{2\eta}\bar f(x-\eta).
$$
$\eta\downarrow0$ として $\kappa_\rho=J/d_+$、従って (2) が完成する。既存稿にある密度の漸近や更新方程式自体に新規性を主張しない。

## What this result does not prove

(1) の入力は必要である。(2) は $A$ を固定してから $r$ を大きくする式で、二つを同時に無制限に増やす誤差評価は与えない。三進一様測度による式から指定した通常整数上の点ごとの漸近を推論できない。非自明周期と非周期逃走の排除はともに未解決。
