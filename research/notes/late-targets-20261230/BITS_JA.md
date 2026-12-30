# M431–M434　上位ビットが遅い到達先に残す情報

2026-12-30。一般証明案、OPEN、独立監査前。proves_collatz=false。

短縮写像 $T$ は偶数で半分、奇数で $(3x+1)/2$。$X=2^m,\ m$ は整数、
$x$ は $[X,2X)$ の整数から一様に取る。$H$ は2の冪、$1\le H\le X$ とし
$$
 B=\left\lfloor H\,\frac{x-X}X\right\rfloor,\qquad Y=T^{6m}x .
$$
$B$ は先頭の1を除いた上位 $\log_2 H$ ビットを読むだけで計算できる。
$N_{b,y}$ を $(B,Y)=(b,y)$ の人数、$N_y=\sum_bN_{b,y}$ とする。目的は
$$
 V(m,H)=\frac1{2HX}\sum_{b,y}|H N_{b,y}-N_y|
$$
の評価である。これは同時分布と、各変数の分布を独立に掛けたものとの全変動距離である。
$D$ を逃走する整数の自然密度とする。[M257–258](../ordinary-traces-20261230/LANDING_JA.md) により逃走類の密度の和であり、一つでもあれば正である。

* $H\to\infty$ なら常に $\liminf V(m,H)\ge D$。特に逃走があれば、同じ始点の上位ビットと終点は漸近独立にならない。
* $H\to\infty,\ H=o(\ln m)$ なら $\lim V(m,H)=D$。さらに [M365 (2)](../phase-gaps-20261230/GAP_JA.md) を使えば $H\le m^{1/20}$ までよい。
* $H\to\infty$ ならその速さによらず、相互情報量は $I(B;Y)=o(\ln H)$。それでも逃走が一つあれば $I(B;Y)\to\infty$。

## M431　逃走する集団の判別

$\alpha=\log_2 3$。一つの逃走類 $C$ とその代表を固定し、[M407](CLOCK_JA.md) の整数 $j_C(x)$ を用いる。
$Y\in C$ と $x\in C$ は同値で、$Y\in C$ なら
$$
 \log_2(x/X)+m+j_C(Y)-6m=\theta(x)\pmod\alpha,\qquad
 \theta(x)=\log_2 x+j_C(x)\pmod\alpha .
$$
M407 の測度 $\rho_C$ は特異である。従って $\epsilon>0$ ごとに、円周上で長さの和が $\epsilon$ 未満の有限個の開円弧の和集合 $O$ があり、$\rho_C(O)>d(C)-\epsilon$。
$[X,3X)$ で $1/(x\ln3)$ の重みを付けた位相の弱収束から、$[X,2X)$ 一様分布でも $x\in C,\theta(x)\notin O$ の確率の上極限は $2\ln3\cdot\epsilon$ 以下。これは各点の重みの比による。

$Y\in C$ のとき、上の式の $\log_2(x/X)$ を $\log_2(1+B/H)$ に替えた位相が $O$ の $2/H$ 近傍に入るか検査する。同時分布での成功確率は少なくとも $d(C)-O(\epsilon)-o(1)$。一方、独立な $B$ と $Y$ では、どの $Y\in C$ でもずらした円弧に入る $B$ の割合は $O(\epsilon)+O_O(1/H)$。
実際、$u\mapsto\log_2(1+u)$ は $0\le u\le1$ で導関数が正の定数以上で、像の長さは $1<\alpha$。この検査には $C,j_C$ を使うが、$V$ 自体には不要である。

有限個の類についてそれぞれ円弧を取り、検査事象の和集合を使える。まず類を固定して $\epsilon$ を小さくし、有限個を増やせば下界を得る。
さらに $D>0$ なら一類だけで実際の成功確率を $d(C)/2$ 以上に保ったまま、独立側の確率を任意に小さくできる。二値の相対エントロピーの下界
$p\ln(1/q)-\ln2$（確率が順に $p,q$）と対数和不等式により、自然対数で測った $I(B;Y)$ は無限大に向かう。

## M432　周期に入る集団での上界

$P$ を一つの固定した正の整数とする。$0\le f\le1,\ f(T^P x)=f(x)$ を満たす整数上の関数を取る。
幅 $0<l\le1$ で
$$
 F(u,l)=\sum_{2^u\le x<2^{u+l}}f(x)/x
$$
とする。$u=m+O(1)$、$|\Delta|\le2$ に対し、正整数 $Q\le m^{0.49}$ について
$$
 |F(u+\Delta,l)-F(u,l)|
 \ll_P l Q/\sqrt m+\varepsilon_Q+O_A(m^{-A}), \qquad
 \varepsilon_Q=\sup_{|\Delta|\le2}\min_{\substack{0\le i\le Q\\k\in\mathbb Z}}
 |\Delta-iP+\alpha k| . \tag{1}
$$
ここで $A>0$ は任意。$f$ は $m$ ごとに変えてよい。

**証明。** $n=P\lfloor m/(3P)\rfloor,\ h=iP$ とする。
$F(u,l)$ は $f(x)$ を $f(T^n x)$ に、$F(u+\Delta,l)$ は $f(T^{n+h}x)$ に置き換えても同じ。
[M401 (1)](../return-phases-20261230/ATOM_JA.md) と同じ一手展開で幅 $l$ を保ち、それぞれ $n,n+h$ 回展開する。残り時間が短くても $f$ が $T^P$ で不変なので、[M309 (A)](../phase-transfer-20261230/SHELL_JA.md) のときだけ好きなだけ $P$ の倍数を足せる。幅が短くても誤差の上界は三倍区間のものが使える。全ての中間位置は $m$ の正の固定倍以上である。

$\pi_n(j)=2^{-n}\binom nj$ とし、区間外は0とする。$u_j=u-n+\alpha j$ として比較する二項は
$$
 \sum_j\pi_n(j) F(u_j,l),\qquad
 \sum_j\pi_{n+h}(j+k) F(u_j+\Delta-h+\alpha k,l).
$$
$|\Delta-h+\alpha k|\le\varepsilon_Q$ とする。区間の移動で端に出る逆数和は $O(\varepsilon_Q+2^{-c m})$。
係数の差の絶対値和は二項分布の単峰性と畳み込みから $O((h+|k|)/\sqrt m)$、各区間の和は $O(l+2^{-cm})$ なので (1) が従う。

**必要な回転の精度。** 鳩の巣原理で既約な $a/b$ を $1\le b\le Q,\ |bP/\alpha-a|\le1/Q$ と取る。
初めの $b$ 個の $iP/\alpha$ は法1で分母 $b$ の格子から $1/Q$ 以内にある。
よって $\varepsilon_Q\ll1/b$。$a\asymp_P b$ で、整数 $2^{bP}$ と $3^a$ の差は少なくとも1。従って $|bP-a\alpha|\gg_P 2^{-O_P(b)}$、ゆえに $b\gg_P\ln Q$。
M365 の $|a\alpha-bP|\gg a^{-8.9}$ を使えば $b\gg_P Q^{1/8.9}$ に改善する。

**各区間を同じ割合にする。** ここでも $H\to\infty$ とする。 $Q=\lfloor m^{0.46}\rfloor$ と選ぶ。
$H=o(\ln m)$、あるいは M365 の下で $H\le m^{1/20}$ なら $H\varepsilon_Q\to0$。
各ビット区間 $[X(1+b/H),X(1+(b+1)/H))$ の対数幅は $l\asymp1/H$。
幅 $l$ ずつ $[m,m+1)$ を敷き詰め、余りは $O(l)$ の逆数和で抑える。(1) で並べた各区間と当該ビット区間の差は $o(1/H)$、従って当該区間の逆数和は
$l F(m,1)+o(1/H)$ である。
区間内で $x/X$ の変動は $1/H$ だから、元の一様分布で
$$
 \mathbb E[f(x)\mathbf1_{B=b}]=F(m,1)/(H\ln2)+o(1/H).
$$
誤差は区間によらない。全ての $b$ で足せば右辺の主項は $\mathbb E f/H$ に替えられる。

## M433　一つの時刻で逃走密度を測る

周期長 $P$ の類で、各 $x$ に周期上の一点 $v(x)$ を付ける。$x$ が $r$ 手で周期に着くとき、そこから周期上で $r$ 手戻した点を使う。$v(T^P x)=v(x)$ である。
一つの周期点 $y$ ごとに、$x$ がその類に属し $T^{6m}v(x)=y$ となる指示関数に M432 を適用する。
[M410](CLOCK_JA.md) により、この固定した類に属して $6m$ でまだ周期に入っていない確率は $o(1)$。従って $Y$ のこの類における同時分布と独立分布の差は、全ビット区間と全到達先で絶対値を足しても $o(1)$ となる。

周期を持つ類を有限個取り、その外側の全変動距離への寄与は両分布に共通の外側の確率以下である。冒頭の $H\to\infty$ と上限の条件の下、有限個を増やして上極限 $D$ を得る。M431 と合わせ
$$
 \boxed{V(m,H)\longrightarrow D.}\tag{2}
$$
例えば $H=2^{\lfloor(\log_2 m)/20\rfloor}$ と取れる。周期側は別に $M_m=\max_{y\ge3}N_y/X$ が M410 により非自明周期がある場合に限り正の極限を持つ。従ってこの $H$ で $\liminf_m(V(m,H)+M_m)=0$ は全予想と同値となる。

## M434　上位ビットに対する情報の割合

$H\to\infty$ の速さは任意とする。このとき、逃走の有無にかかわらず
$$
 \boxed{\displaystyle \frac{I(B;Y)}{\ln H}\longrightarrow0.}\tag{3}
$$
M431 と合わせると、逃走があれば情報量そのものは発散するが、読んだビット数に占める割合は消える。

**大部分を覆う。** 固定した $\epsilon>0$ に対し [M262](../ordinary-traces-20261230/MOVING_JA.md) の互いに素な有限個の $F_z$ を選ぶ。$z$ は非周期の奇数単元。
$z$ までの手数を $k$、奇数入力数を $n$、最初の奇数までの手数を $j$ とする。
次の条件を満たす事象を $A$ とし、固定した $K,C$ を十分大きく取れば、十分大きい $m$ で $\Pr(A)>1-\epsilon$ とできる。
$$
 x\in\bigcup_z F_z,\qquad |k-a_m|\le K\sqrt m,\qquad
 \mathcal G_n(C):\ |S_i-2i|\le i/100+C\ (1\le i\le n).
$$
ここで $S_i$ は $z$ に着く直前の $i$ 個の奇数入力からの逆ギャップ和である。
この制限の取り外しは [M397](../return-phases-20261230/CLOCK_JA.md) の固定 $z$ での議論を使う。具体的には三倍幅の逆数重みで、固定した制限での中央の質量を先に取り、$K,C$ と $j$ の有限切断を広げると $d(F_z)$ に達する。二倍幅の一様分布は三倍幅の逆数重みの定数倍以下なので、漏れの確率も小さくできる。
$A$ では $Y$ は $(z,k)$ の関数であり、この組は $O_\epsilon(\sqrt m)$ 通りである。

**短い区間と到達手数の同時上界。** $H\le\exp(\sqrt m)$ の場合に
$$
 \sup_{b,z,k}\Pr(A,B=b,\text{選んだ根と手数が }z,k)
 \ll_\epsilon \frac{\ln(2H)}{H\sqrt m}\tag{4}
$$
を示す。[M276](../ordinary-traces-20261230/FIBRE_JA.md) の実数区間の証明で総和を固定したままにする。
$h=1/H$、$B_i$ は [M421](RECORD_JA.md) の逆語の加算項であり、ビット番号 $B$ と区別する。
$x=2^{k-\alpha n}(z-B_n)$ と $c_*z\le z-B_n\le z$ より、$k$ ごとに $n$ の候補は $O_z(1)$ 個で $n=m/\mu+O_\epsilon(\sqrt m)$。さらに $B=b$ なら $B_n$ は幅 $O_z(h)$ の一つの区間にある。

$r=\lceil1000\log_2(2H)\rceil$ とし、$B_r$ がこの区間を両側に $O_C(h)$ 広げたものに入る条件を課す。$\mathcal G_n(C)$ では $|B_i-B_r|\ll_C2^{-(\mu-0.01)r}\ll_C h$（$i\ge r$）なので必要条件であり、これを残すと後の $B_i$ も幅 $O_{C,z}(h)$ にある。
[M234](../ordinary-traces-20261230/LOCAL_JA.md) の $f_i$ にこの先頭 $r$ ギャップの条件を加えたものを $f_i^*$ と書く。
$i_0=\lceil5r/4\rceil$ で
$$
 \|f^*_{i_0}\|_1\ll_\epsilon rh,\qquad
 \|f_i^*-f_{i-1}^{*}\ast \pi_1\|_1\ll_\epsilon h\exp(-c\ln^2(i+2))\quad(i>i_0).
$$
ここで $f_{i-1}^{*}\ast \pi_1$ は総和座標の畳み込みを表す。
実際、初項は $S_{i_0}=d$ ごとに $2^d B_{i_0}$ が一剰余に入る個数を使う。
$d-\alpha i_0\ge\log_2 H$ が十分大きい $H$ で成立するので $O_\epsilon(h)$、総和の候補は $O_C(r)$ 個。
差では M234 の二つの切断 $\lfloor0.80i\rfloor,\lfloor0.81i\rfloor$ はともに $r$ 以上で、どちらの切断点 $l$ でも $S_l-\alpha i\ge(1.99\cdot0.80-\alpha)i-O_C(1)\ge\log_2 H$。従って同稿 (8) に $O_\epsilon(h)$ の因子が付く。先頭条件は切断後も残るので、違反を除く誤差と一桁差の両方で同じ因子が付く。これは固定長だけの定理を増大する $r$ にそのまま適用する手順を避けるためである。

[M423 (5)](RECORD_JA.md) の畳み込みで $i_0=o(n)$ を使うと、$\|f_n^*\|_\infty\ll_\epsilon rh/\sqrt m$。$i\le n/2$ では二項の最大値、以後は差の尾を用いる。
$S_n=k-j$ を指定した始点数を $X$ で割ると
$2^{k-j}3^{-n} f^*_n(k-j)/X\ll_\epsilon2^{-j}rh/\sqrt m$ 以下。$j$ と候補の $n$ で足せば (4) が従う。

**エントロピー。** $\mathcal H$ を自然対数の Shannon エントロピーとする。
(4) を $\Pr(A)$ で割り、最大確率の負の対数で下から抑えると
$$
 \mathcal H(B,z,k\mid A)\ge \ln H+\tfrac12\ln m-\ln\ln(2H)-O_\epsilon(1).
$$
一方 $\mathcal H(z,k\mid A)\le\tfrac12\ln m+O_\epsilon(1)$。
$Y$ を与えるより $(z,k)$ を与えた方が条件付きエントロピーは増えないので
$$
 \mathcal H(B\mid Y)\ge\Pr(A)\mathcal H(B\mid z,k,A)
 \ge(1-\epsilon)(\ln H-\ln\ln(2H)-O_\epsilon(1)).
$$
$H>\exp(\sqrt m)$ の場合は (4) を使わず $\Pr(B=b\mid A)\le1/(H\Pr(A))$ から出発しても、$\tfrac12\ln m=o(\ln H)$ なので十分である。
$\mathcal H(B)=\ln H$ を用い、最後に $\epsilon\downarrow0$ として (3) を得る。

## What this result does not prove

(2) に必要な $H$ の上限を (3) に合わせて外すことはできない。例えば $H=X$ なら $B$ が $x$ 全体を与え、全員が1に着くとしても二周期の位置は $B$ から決まる。M410 からその場合 $V(m,X)\to1/2$ である。
(3) は情報量が有界であることを示さず、M431 と矛盾しない。$V$ の消滅も未証明であり、いずれの反例も排除していない。
