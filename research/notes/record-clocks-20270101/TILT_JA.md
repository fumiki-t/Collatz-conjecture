# M697–699　逆ギャップの分布を傾けても残る局所評価

2027-01-01。一般証明候補、独立数学監査前、OPEN。proves_collatz=false。

[M233](../ordinary-traces-20261230/JOINT_JA.md) と [M234–235](../ordinary-traces-20261230/LOCAL_JA.md) から始める。$\log$ は底2、$\ln$ は自然対数。
$$
 \alpha=\log 3,\quad b=9/5,\quad
 S_i=\sum_{j=1}^i e_j,\quad W_i=S_i-bi,\quad
 B_i=\sum_{j=1}^i3^{j-1}2^{-S_j}.
$$
独立な正整数の法を
$$
 p_\lambda(e)=2^{-e}\exp(\lambda(e-2)-\psi(\lambda)),\qquad
 \psi(\lambda)=\ln\sum_{e\ge1}2^{-e}\exp(\lambda(e-2))
$$
とする。$\lambda$ は原点の近くの実数。$\psi'(0)=0,\ \psi''(0)=2$。この法の $i$ 回畳み込みを $\pi_i^\lambda$ とし、上付きなしは $\lambda=0$。

$\mathcal G_n$ を全 $1\le i\le n$ で $W_i>0$ となる条件とする。$P$ として先頭の固定個のギャップに任意の固定条件をつけてもよい。長さ不足では外す。三進整数 $y$ に対し
$$
 f^\lambda_{n,h}(y,t)=3^{n+h}\Pr_\lambda(\mathcal G_n,P,\ B_n\equiv y\bmod3^{n+h},\ S_n=t),\quad
 f^\lambda_n=f^\lambda_{n,0},\quad f^\lambda_0=\mathbf1_{t=0}.
$$
$F_n^\lambda$ を $f_n^\lambda$ の総和座標 $t$ での和とする。原則 $P$ は空とし、必要な場合は明示する。$P$ の有無で $g_P$、$g$ を区別する。以下のノルムは $t$ についての絶対値和、上界は $y$ に一様である。

## M697　有限区間で作る重み

まず
$$
 \Delta_i=f_i-f_{i-1}*\pi_1,\qquad
 \|\Delta_i\|_1\ll\exp(-c\ln^2(i+2)),\qquad
 F_i(y)\to g_P(y),\qquad \inf_{3\nmid y}g(y)>0.                         \tag{1}
$$
畳み込みは総和座標だけについて取る。実際、先頭 $r$ 個で $\mathcal G_r$ を満たせば $B_r\le C_b=\frac13\sum_{i\ge1}2^{-(b-\alpha)i}$。総和 $d$ を固定すると $2^dB_r$ は整数で単射であり、$d\ge\alpha l$ なら
$$
 3^l\Pr(\mathcal G_r,S_r=d,B_r\equiv u\bmod 3^l)
 \le 3^l2^{-d}(1+C_b2^d3^{-l})\ll1 .                                 \tag{2}
$$
単射は $3^{r-1}$ を引いて2進付値から最後のギャップを読み、最後は総和を使う。

[M234 (9)](../ordinary-traces-20261230/LOCAL_JA.md) の切断を $r_-=\lfloor0.90i\rfloor,\ r=\lfloor0.92i\rfloor$ に替える。$0.90 b>\alpha$ である。両項の制限を $r$ までに緩めて生じる違反は、$r_-$ より後のある長さ $k\ge r-r_-$ で総和が $bk$ 以下。$r_-$ までの (2) を $l=i$ または $i-1$ で用い、後半の語ごとに必要な剰余を指定し、$d\le20i$ を足しても幾何分布の下側指数尾で指数的に小さい。$d>20i$ は $3^i\Pr(S_i>20i)$ で足りる。制限を外した後の差は $r$ で切る。固定 $d$ で後半に必要な下 $l-r$ 桁を指定すると、先頭の剰余は $B_r\equiv y-3^r2^{-d}B'_{i-r}\bmod3^l$ と一意。従って (2) により後半の正規化した密度差の一様平均の定数倍で足りる。下 $i-r$ 桁と一桁少ないものの差へ M233 (1) を使い、$O(i)$ 通りの $d$ を吸収すると (1) を得る。同じ証明で任意の $A>0$ に対し、ある $\eta_A>0$ があり
$$
 \|f_{i,h}-f_i\|_1\ll_A i^{-A}\quad(0\le h\le\eta_A i).                  \tag{3}
$$
実際 $0.90 b>(1+\eta_A)\alpha$ と $h\le\delta_{A+2}(i-r)$ を満たせばよい。ここでは M233 の余分の桁の版を使う。

(1) の収束は総和を取り望遠和にする。正値については M235 の $C,\eta=1/100$ を使い、最初に $e>C+b+1$ を入れ $z=(2^e y-1)/3$ を単元にする。$e$ は連続6整数から選べる。$z$ から同稿の $|S_i-2i|\le\eta i+C$ を満たす全ての語を続けられるので、係数 $3\cdot2^{-e}$ を掛けても共通の正下界がある。

## M698　最後に最小になる位置で切る

$K$ は大きい整数。$i\ge K$ で以下の三条件を満たす語だけを取る。
$$
 \mathcal G_i,\qquad B_i\equiv y\bmod3^i,\qquad
 W_i\le W_j\quad(K\le j<i).
$$
重み $3^i\prod_{j\le i}p_\lambda(e_j)$ で、出力 $z=2^{S_i}(y-B_i)/3^i$ と総和 $S_i$ を記録する正の作用素を $A_i$ とする。$K,\lambda$ を略記した。$A_i f$ はこの重みで $f(z,t-S_i)$ を足す。総和を見ない時は $f(z)$ を足す。先頭条件つきは $A_i^P$ と書く。$n\ge K$ で
$$
 f_n^\lambda=\sum_{i=K}^n A_i f_{n-i}^\lambda.                            \tag{4}
$$
実際、$K,\ldots,n$ での最後の最小位置 $i$ の後は $W_j>W_i$ が必要十分。残りの合同も出力 $z$ での合同である。先頭条件つきでは $K$ を指定長以上にして左辺と $A_i$ だけに $P$ を入れる。$f_{n,h}$ にも同じ分解を使える。そのとき末尾長0では $f^\lambda_{0,h}(z,t)=3^h\mathbf1_{3^h\mid z,\ t=0}$ を用いる。

**長い切れ目の費用。** $i\ge 2K$ なら絶対定数 $c>0$ で
$$
                      A_i1\ll e^{-ci} .                                \tag{5}
$$
$\lambda$ が十分小さければ一様。実際、$r=\lfloor0.92i\rfloor\ge K$ から先の和は $b(i-r)$ 以下。先頭 $r$ 個で (2) を $l=i$ に用いれば、$\lambda=0$ で $d\le20i$ の寄与は $O(i)$ 倍の幾何下側尾。傾斜の費用は $\exp(O(|\lambda|i))$ で吸収する。$d>20i$ は傾けた法でも指数尾である。

以下 $P$ を外し、$|\lambda|K\le1$。$i\le4K$ なら
$$
 \Delta_i^\lambda=f_i^\lambda-f_{i-1}^\lambda*\pi_1^\lambda
 =e^{\lambda(t-2i)-i\psi(\lambda)}\Delta_i(y,t),\qquad
 \|\Delta_i^\lambda\|_1\ll e^{-c\ln^2(i+2)}.                              \tag{6}
$$
実際 $t\le20i$ の倍率は有界で、残りは指数尾。(3) の差にも同じ考えを使える。従って $F_i^\lambda$ はこの範囲で一様有界であり、$H(y)=F_K^\lambda(y)$ は単元で共通の正下界を持つ。これは (1) で $t>20K$ を落とし、残りの倍率を下から抑えればよい。非単元では $H=0$。

$K\le i\le 3K$ で $F_i^\lambda=H+O(e^{-c\ln^2K})$。(4) を $n=3K$ で総和し、$A_i1\le F_i^\lambda$ と (5) を使うと
$$
 (1-\epsilon_K)H\le\sum_{i=K}^{2K}A_iH
 \le\sum_{i\ge K}A_iH\le (1+\epsilon_K)H,\qquad
 \epsilon_K=C e^{-c'\ln^2 K}.                                             \tag{7}
$$
非単元では両辺零。ここが総和ごとに別の最大値で評価する手順と異なる。切るたびに一定の損失を払うと、小さい確率には使えない。

## M699　傾けた中心での局所極限

固定 $0<\delta<1/2$、$n\to\infty,\ |\lambda|\le n^{-\delta}$ とする。$P$ の有無を問わず
$$
 \boxed{\sup_{y,t}|f_n^\lambda(y,t)-g_P(y)\pi_n^\lambda(t)|
                      =o(n^{-1/2}).}                                  \tag{8}
$$
さらに任意の固定 $\epsilon>0$ に対しある $\eta>0,\ C<\infty$（$\delta,\epsilon$ に依存）で
$$
 f_{n,h}^\lambda(y,t)\le C n^{-1/2}\exp(\epsilon h)
          \qquad(0\le h\le\eta n).                                     \tag{9}
$$

**誤差の反復。** $K=\lfloor n^{\delta/2}\rfloor$ とし、同じ $\lambda,K$ を用いて長さ $j\le n$ まで扱う。$P$ なしで (4) の差を取ると $j>K$ で
$$
 \Delta_j^\lambda=\sum_{i=K}^{j-1}A_i\Delta_{j-i}^\lambda+A_j f_0 .
$$
$K\le j\le3K$ で (6) より $\|\Delta_j^\lambda(y,\cdot)\|_1/H(y)\ll_A K^{-A}$ が全単元で成り立つ。非単元にはこの区間で差自体がない。$j>3K$ では $j-i<K$ の項は (5),(6) で合わせて $O(e^{-cK})$。従ってこの比のそれまでの最大値は、各段で高々 $1+\epsilon_K$ 倍し $O(e^{-cK})$ を足すだけでよい。$n$ は $K$ の固定冪以下なので全 $K\le j\le n$ で $O_A(K^{-A})$ が保たれる。$P$ つきは (6) と $A_i^P\le A_i$ による一回の分解で従う。従って任意の $a$ について
$$
             \|\Delta_j^\lambda\|_1\ll_{a,\delta,P}(1+j)^{-a}
             \qquad (1\le j\le n).                                     \tag{10}
$$
$P$ を初めて課す有限長の差も (6) の恒等式に従う。

$f_n^\lambda=\pi_n^\lambda+\sum_{i=1}^n\Delta_i^\lambda*\pi_{n-i}^\lambda$ に戻す。$\pi_l^\lambda$ の最大値は $O((l+1)^{-1/2})$、一点ずらす差の最大値は $O((l+1)^{-1})$。幾何分布の和の二項係数表示と単峰性、二分した畳み込みから従う。有限個の $i$ では総和座標を有界範囲に切ってから $\pi_n^\lambda$ に置換し、係数は $\lambda\to0$ で戻す。$i\le n/2$ の残りは (10) の尾の定数倍と $n^{-1/2}$ の積、以降は任意冪で小さい。これで (8) が出る。

**余分な桁。** 上からだけなので $P$ は外す。$h\le\eta_A K$ で (3),(6) より $K\le j\le3K$ に対して $\|f_{j,h}^\lambda-f_j^\lambda\|_1\ll_A K^{-A}$。その先は (4) を両者から引き、同じ反復を行う。長さ $<K$ の部分は $\|f_{l,h}^\lambda\|_1\le3^h F_l^\lambda\ll3^h$ なので (5) で吸収するため $\eta_A$ をさらに小さくする。従って $A$ を十分大きく固定すればこの範囲で (9) が従う。

$h>\eta_A K$ には別の長さを使う。$D=\lceil C_0h\rceil$ として $C_0$ を十分大きく、$\eta$ を小さくして $4K\le D<n/2$。同じ $K$ の (4) を残りの長さが初めて $D$ 以下になるまで反復する。残り $l$ ごとのそれまでの積作用素の質量は合計 $O(n)$ 以下で十分。実際、一段の総和を $A=\sum_{i\ge K}A_i$ と置くと $A1=O(K)$、非単元では0。従って $A^u1\ll K(1+\epsilon_K)^{u-1}H$ であり、$1\le u\le n/K$ を足せる。制約があっても正の和の一部である。

$l\ge D/2$ なら $bl\ge\alpha(l+h)$ なので、(2) と $t'\le20l$ での傾斜、残りの指数尾から $\|f_{l,h}^\lambda\|_1\ll(1+l)e^{C|\lambda|l}$。$l<D/2$ なら最後に切った長さは $D/2$ より大きいので、その作用素の質量は (5) により合わせて $O(e^{-cD/2})$。今回は最後の一段の直前までの積を上の $O(n)$ で抑え、残りには $3^hF_l^\lambda\ll 3^h$ を使う。$C_0$ の選択で後者を吸収する。結局、多項式倍の $\exp(C|\lambda|D)$ であり、$h\gg n^{\delta/2}$、$|\lambda|\to0$ により (9) が従う。

### 多項式より遅く傾斜を戻す

実は **(8),(9) の双方**が
$$
             |\lambda|\le\exp(-100\sqrt{\ln n})                         \tag{10a}
$$
で成り立つ。以下は漸近範囲での定数であり、発効点の大きさを問題にしない。

1. $i$ ギャップ、余分の桁 $0\le h\le\sqrt i$ に対して (3) の右辺を $O(e^{-(\ln i)^2/100})$ にできる。実際、M233 の後半の長さを $N=i-\lfloor0.92i\rfloor$ とし、$N-1\le l<N+h$ での一桁評価を使う。M233 (6) の積を $J=\lfloor(\ln N)/(5\ln5)\rfloor$ 因子で止めると、$l_J=\lfloor l/5^J\rfloor\gg N^{4/5}$ なので $l_J-(l-N)>0$。各因子は M233 (5) の同じ定数を使い $N^{-1/2}$ 以下、$J\ge(\ln N)/(6\ln5)$。M233 (2) で平方根を取った後の指数係数は $1/(24\ln5)>1/100$。桁、総和、$N$ と $i$ の比で失う多項式を吸収できる。一桁少ない場合も含むので (1) の差にも同じ係数を使える。
2. $K=\lfloor\exp(100\sqrt{\ln n})\rfloor$。上記の絶対値和評価から (6) を指数係数 $1/200$ で使え、(7) の $\epsilon_K$ は $O(e^{-(\ln K)^2/500})=O(n^{-19})$ 以下。$K\le j\le n$ の反復後の (10) の左辺は $O(n^{-15})$ 以下で足りる。$j<K$ では (6) がそのまま使える。よって (8) が従う。
3. (9) は $h\le\sqrt K$ で上の1を初期条件に同じ反復を行う。$3^h e^{-cK}$ は吸収できる。$h>\sqrt K$ では $D=\max(4K,\lceil C_0 h\rceil)$ に変更すれば $|\lambda|D=O(1+|\lambda|h)$ であり、多項式は $\exp(\epsilon h)$ に吸収できる。よって (9) も従う。

## What this result does not prove

$\lambda$ を零から離して固定した場合の局所極限は未証明。切れ目は後の語を見て決めるので、そこで元の法の独立性を仮定しない。(4) は条件を含めた有限和の等式である。特定の正整数の軌道の奇偶が独立な確率変数の列になるという結論もない。
