# M521–M526　最小値ごとに手数の違う逆像を同時に数える

2026-12-31。OPEN、独立数学監査前。proves_collatz=false。比較は [先行研究と前回の訂正](AUDIT_JA.md) にまとめた。特に plasma-ai L14199 でも初到達前の最小値を保持する。ここでは [M498–499](../transport-profile-20261231/TRANSPORT_JA.md) のみから必要な一様評価を直接導き、密度への換算を分ける。

## M521　定義と主張

正の奇数で $e(x)=v_2(3x+1)$、$Ux=(3x+1)2^{-e(x)}$、$S_j(x)=\sum_{0\le i<j} e(U^ix)$。$T$ は奇数で $(3x+1)/2$、偶数で $x/2$。$\log=\log_2,\ \alpha=\log 3,\ \mu=2-\alpha,\ \nu=2-\log(10/3),\ \kappa=\ln(4/3)/2$。独立な幾何ギャップの和の分布を
$$
 \pi_j(t)=2^{-t}\binom{t-1}{j-1}\quad(t\ge j\ge1),\qquad
 \pi_0=\delta_0,\quad p_j=\pi_j(2j)\asymp(1+j)^{-1/2}
$$
とする。台の外は0。$p_0=1$ であり、$j>0$ では $p_j=4^{-j}\binom{2j}{j}/2$。
$$
 A_r(v,t)=\sum_{\substack{x\ {\rm odd},\ U^rx=v,\ S_r(x)=t\\ U^i x>v\ (0\le i<r)}}1/x .
$$
$A_r$ は初めて $v$ 以下になったとき $v$ に等しい始点を数える。定数 $\delta,C>0$ として
$$
 V_n=\{v\ {\rm odd}: 1\le v\le 2^{Cn},\ U^i v\ge v\ (1\le i\le\lfloor\delta n\rfloor)\}.
$$
各 $v$ ごとに別々に $0\le r_v\le n$ を選んでよい。任意の $B>0,\ Y\ge1$ で
$$
 \boxed{\sum_{v\in V_n,\ v\ge Y}\frac{A_{r_v}(v,2r_v)}{p_{r_v}}
        \ll_{B,C,\delta}(1+\log Y)^{-B}.} \tag{1}
$$
さらに $\mathcal M=\{v\ {\rm odd}: U^iv\ge v\ (i\ge0)\}$ と置く。$v\in\mathcal M$ に対し、正整数全体のうち全軌道の最小値が $v$ の集合を $G_v$ とする。
$$
 \boxed{\lim_{r\to\infty} A_r(v,2r)/p_r = a_v=\kappa d(G_v).} \tag{2}
$$
$d$ は自然密度。$3\nmid v$ なら $a_v\gg 1/v$、$3\mid v$ なら $a_v=0$。存在と正値は密度定理を経由せずにも得られる。(1) は各 $r_v$ で最大を取った後で足すことを許す。例えば $r_v\to\infty$ が各固定 $v\in\mathcal M$ で成立するなら、$V_n$ 外を0で埋めた重み列は $(a_v\mathbf1_{v\in\mathcal M})$ に絶対値和で収束する。固定した $v\notin\mathcal M$ はやがて $V_n$ を外れるからである。

## M522　境界を越える項を明示する

M498 の $P=P_0$ は $(x,u)$ を $(Ux,u+e(x))$ に送る。$Q$ は手数だけに $\pi_1$ を畳み込む。$\beta_0=H$ は $H(x,u)=\mathbf1_{u=0}/x$。$k\ge1$ では M499 の $\beta_k=\mathbf1_{x\ge2\cdot3^k}D_k^1$ を用いる。$g_i=g_i^0$ とすると
$$
 g_{k+1}=P\beta_k-\beta_{k+1}-\mathbf1_{k=0}QH,\qquad
 J_i=\sum_{k=0}^iQ^{i-k}\beta_k,\qquad
 PJ_i-J_{i+1}=\sum_{k=0}^i Q^{i-k}g_{k+1}.
$$
$L$ は $\mathbf1_{x>v}$ を掛ける作用素、$H_v(w)=\inf\{j\ge0: U^j w\le v\}$ とする。空集合の下限は無限大。$A_r(v,t)=((PL)^r H)(v,t)$ だから
$$
\begin{aligned}
 A_r(v,t)&=J_r(v,t)\\
 &+\sum_{\substack{k,j\ge0\\ k+1+j\le r}}
 \sum_{\substack{w,u:\ H_v(w)=j\\ U^j w=v}}
 \big[g_{k+1}(w,u)-(P(I-L)\beta_k)(w,u)\big]\,
 \pi_{r-k-1-j}(t-u-S_j(w)). \tag{3}
\end{aligned}
$$
実際、$(PL)^r H-J_r$ は $(PL)^{r-1-i}(PLJ_i-J_{i+1})$ の $0\le i<r$ の和。$Q$ は $L,P$ と可換である。$j=0$ は $w=v$ であり省けない。$r=0$ も含む。固定した手数では逆像もギャップ語も有限である。

## M523　点ごとの核と重み付き総和

(3) の核を $p_r$ で割る。$\ell=k+1+j$ とすると
$$
 \frac{\pi_{r-\ell}(2r-u-S_j(w))}{p_r}
 \ll \sqrt{1+u+\log w}. \tag{4}
$$
$J_r$ の項も $\ell=k,\ j=0,\ w=v$ でよい。$\ell\le r/2$ なら分布の最大値を使う。そうでなければ、$j$ 手の各入力は3以上なので $S_j(w)\le(2-\nu)j+\log w$。引数は平均 $2(r-\ell)$ より $\nu\ell-u-\log w$ 以上大きい。$r>4(1+u+\log w)/\nu$ なら独立な幾何変数の指数モーメントにより確率は $O(e^{-cr})$、残りは確率1の上界で足りる。固定した $k,j,u,w$ では Stirling の公式で左辺は1に収束する。

任意の固定 $D>0$ で
$$
 \sum_{i\ge1,w,u}(1+i+u+\log w)^D |g_i(w,u)|<\infty. \tag{5}
$$
M499 の $i$ の任意冪の評価に加え $\sum_{w,u}2^{(u+\log w)/2}|g_i(w,u)|\le C_0^i$ を使えばよい。後者は [M532 (5) の証明](POSITIVE_JA.md) の通りである。すなわち $f_i$ は $w<2\cdot3^i$ で $2\cdot3^i\pi_i(u)/w$ 以下の絶対値を持つ。他方の成分では親 $(x,t)$ ごとに $u+\log w=t+\log(3x+1)$ で、追加因子 $1/(3x+1)$ がある。$\sum_x x^{-3/2}<\infty$ である。$u+\log w$ が十分大きい定数倍の $i$ 以上の場合だけ指数評価を使う。

## M524　最小値が大きい部分をまとめて評価する

まず $l\ge0$ 整数、$v\in V_n$ の一つの倍区間で
$$
 \sum_{k,u,\ v\in V_n\cap[2^l,2^{l+1})}
 (1+k+u+l)^D|\beta_k(v,u)|\ll_{D,B,C,\delta}(1+l)^{-B}. \tag{6}
$$
実際 $l\le Cn$。小さい固定 $c>0$ で $m=\lfloor cl\rfloor\le\min(l,\lfloor\delta n\rfloor)$。途中の偶数は次の奇数以上なので $T^m v\ge v$。$q$ がこの $m$ 手の奇数回数なら $T^m v\le 3^q2^{-m}v+(3/2)^m$。大きな $l$ では $q>3m/5$。長さ $m$ のパリティ語と法 $2^m$ の剰余は一対一なので、二項尾より候補は $O(2^{l-c'l})$ 個。

台から $k\le l+1$。各 $k$ で生存条件を外した区間和 $\sum_v|\beta_k(v,u)|$ は $O(\pi_k(u))$ である。実際 $k\ge1$ なら $v\ge2\cdot3^k$ の部分に限り、二つの非負項の分子は法 $3^k$ の一周期の平均がともに $\pi_k(u)$。$k=0$ も直接従う。従って $u>10(l+1)$ は冪重みを入れても指数的に小さい。残りでは $k\le c'l/2$ に M499 の $2^{k+1}/v$ と候補数を使い、それ以上に M498 (2) の任意冪の評価を使う。切断と交わる区間は下端を $2\cdot3^k$ に移した倍区間で覆える。これで (6) が従う。

(3) で一つの $w$ を固定する。対応する $v$ は $w,Uw,\dots,U^nw$ の過去の全値より真に小さい更新点か最初の点である。$V_n$ に入る更新点の次の更新まで少なくとも $1+\lfloor\delta n\rfloor$ 手ある。従って高々 $1+1/\delta$ 個である。$g$ の項では $w\ge v\ge Y$ なので (4),(5) でよい。

補正項では親 $(x,t)$ が $x\le v\le w=Ux\le2x$ を満たす。$w$ から $v$ までは全点が $v$ 以上で、その後も $\lfloor\delta n\rfloor$ 手は $v$ 以上。従って **親も $V_n$ に入り** $x\ge Y/2$。同じ更新点の個数評価と $u+\log w=t+\log(3x+1)$ により (6) を足せばよい。$J_r$ も (6) でよい。各倍区間の指数 $B$ をあらかじめ大きく取れば (1) を得る。

## M525　固定最小値と無限遠での流束

$v\in\mathcal M$ を固定する。$H_v(w)$ が有限で到着値が $v$ であることは $w\in G_v$ と同値。(4),(5) と有限個の親 $x\le v$ に対する (6) の手数モーメントの議論で、(3) の極限は
$$
 a_v=J(v)+\sum_{w\in G_v,\ w\ {\rm odd}}\sum_{i,u}g_i(w,u)
     -\sum_{x\le v,\ x\ {\rm odd},\ Ux\in G_v} J(x),\qquad
 J(x)=\sum_{k,u}\beta_k(x,u).
$$
特に極限の存在には自然密度を必要としない。[M502 (4)](../transport-profile-20261231/SLICE_JA.md) と同じく $\sum_{i,u}g_i=(P-I)J$（手数を合算）。$w$ の和を $w\le X$ で切り、$x>v$ なら $x\in G_v\iff Ux\in G_v$、$x\le v$ では $v$ のみが属することを使う。$X>2v$ なら有限の補正を合わせて
$$
 a_v=\lim_{X\to\infty}\sum_{x\in G_v,\ x\ {\rm odd}}
 J(x)(\mathbf1_{Ux\le X}-\mathbf1_{x\le X}).
$$
$G_v=F_v\setminus\bigcup_{1\le w<v} F_w$。$F_w$ は $T$ で $w$ に到達する集合。交われば入れ子なので [M263](../ordinary-traces-20261230/MOVING_JA.md) の剰余別密度が有限差にも使える。従って M502 (4) の倍区間の証明をそのまま使える。各固定 $e$ の流束は $2^{-e-1}d(G_v)\ln(2^e/3)$、大きい $e$ の尾は全体で抑えられ、(2) となる。

各合流類 $C$ で $\sum_{v\in C\cap\mathcal M} d(G_v)=d(C)$ も確認しておく。周期類では周期最小値以下だけを使う。逃走類では一つの軌道 $y_j$ について M263 (4) の $d(F_{y_j})\uparrow d(C)$ と $F_{y_j}\subset\bigcup_{v\le y_j,\ v\in C}G_v$（$v\notin\mathcal M$ では空）を使う。全類の合計が1となるのは [M257](../ordinary-traces-20261230/LANDING_JA.md) の全変動評価による。自然密度の可算加法性を仮定していない。

## M526　正値と整数の個数

$3\mid v$ なら前の奇数が存在しない。$3\nmid v$ とする。[M235 (10)](../ordinary-traces-20261230/LOCAL_JA.md) の共通定数を $C_*$ とし逆操作の最初のギャップ $e$ を十分大きな固定区間の連続6整数から選ぶ。$y=(2^e v-1)/3$ が奇数単元となるようにできる（法9）。以後 $r-1$ 個の逆ギャップは総和 $2r-e$、$S'_i\ge1.99i-C_*$ とする。逆アフィン項 $B'_i=\sum_{j=1}^i3^{j-1}2^{-S'_j}$ には共通上界がある。従って最初の $e$ を十分大きくしておくと、全ての中間値 $2^{S'_i}3^{-i}(y-B'_i)$ は $v$ より大きい。M235 により、十分大きい $r$ で異なる始点が $\gg 2^{\mu r}/\sqrt r$ 個ある。各始点は $v2^{\mu r}$ 以下だから $a_v\gg1/v$。逆に初到着までは全点相異なり [M509](../transport-profile-20261231/CYCLE_JA.md) で
$$
 c_0v2^{\mu r}\le x\le v2^{\mu r} \tag{7}
$$
となる（絶対定数 $c_0>0$）。従って各固定単元 $v\in\mathcal M$ の始点数は $\asymp_v 2^{\mu r}/\sqrt r$。

## What this result does not prove

大きい最小値の総寄与を小さくしても、ある固定 $v>1$ が永久に下がらない可能性は残る。最小値の分布の収束速度は (1) だけでは分からない。全ての $v>1$ が脱落することは未証明。
