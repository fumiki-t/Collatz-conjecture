# M502–M508　奇数回数がちょうど一つの値であるとき、次は奇数か

2026-12-31。OPEN、独立数学監査前。proves_collatz=false。

短縮写像 $T$ は偶数を半分にし、奇数を $(3x+1)/2$ にする。$q_s(x)$ は $x,Tx,\ldots,T^{s-1}x$ のうち奇数の個数。次の一点だけを符号に使う。
$$
 B(s,n)=\sum_{\substack{1\le x<2^s,\ x\ {\rm odd}\\ q_s(x)=n}}
 \frac{2\mathbf1_{T^s x\ {\rm odd}}-1}{x},\qquad
 \alpha=\log_2 3,\quad\kappa=\tfrac12\ln(4/3).
$$
$B$ は条件付き平均ではない。$\Phi$ を標準正規分布の累積分布関数、$d_1$ を1に至る正整数の自然密度とする。主張は
$$
 \boxed{
 B(s,n)=\kappa\left[1-d_1-\Phi\left(\frac{s-2n}{\sqrt{2n}}\right)\right]+o(1)
 }\tag{1}
$$
ただし $n\to\infty,\ s-n\log_2(10/3)\to+\infty,\ 2n-s\to+\infty$。
特に
$$
 \boxed{\lim_{m\to\infty} B(9m,5m)=\kappa(1-d_1).} \tag{2}
$$
右辺が0であることはコラッツ予想と同値である。**密度の同定を使わず**にその同値性を示す経路も以下に記す。既存の [M305–307](../harmonic-output-20261230/README.md) は全ての奇数回数を合計した後で時間で割る。今回は回数を一点に固定し、時間で割らない。個別の逃走軌道で奇数頻度の極限を仮定しない。

## M502　類ごとの係数の合計

[M498–501](TRANSPORT_JA.md) の $b=0$ を使い、
$$
 w_C=\sum_{l,a}F_C^0(l,a)=\sum_{i,v\in C,u}g_i^0(v,u)
$$
と書く。右辺で類に属するのは $v$ だけで、$i\ge1,u\in\mathbb Z$。以下を示す。
$$
 w_C>0,\qquad \sum_C w_C=\kappa,\qquad w_C=\kappa d(C). \tag{3}
$$
最後だけ [M257](../ordinary-traces-20261230/LANDING_JA.md) を使う。総手数を足した既存の質量流束式と重複するので [比較表](PRIOR_JA.md) も参照。

**全類での正値。** 手数を足すことを上線で表す。$k(y)$ は $y<L_k$ となる最初の $k\ge1$。$\overline M_N^0(y)=1/y+\sum_{n=1}^N\overline D_n^0(y)$ で、$\beta$ の寄与を初期値に足すと $h_{\min(N,k(y)-1)}(y)$。これは $O(2^{k(y)}/y)$ で、$y\to\infty$ で0となる。

逃走類なら $y=y_j,N=2j$ として M501 (6) と同じ一度の到着を使うと $\overline M_{2j}^0(y_j)\to w_C$。$y_0$ を奇数単元に選ぶ。$U^j y_0=y_j$ だから $\overline M_{2j}^0(y_j)\ge\overline M_j^0(y_0)\ge h_j(y_0)\gg1/y_0$。最後は [M235 (10)](../ordinary-traces-20261230/LOCAL_JA.md) の中央の総手数を足せばよい。

周期類なら周期上の奇数 $y$ への到着回数を $N$ で割る。同じ類の固定成分は極限 $1/q$、他の類は0、各成分について1以下なので $\overline M_N^0(y)/N\to w_C/q$。周期外の奇数単元 $z$ で $Uz=y$ を選ぶ。$z=(2^e y-1)/3$ は法9で分子が3か6となる $e$ により無限個ある。$N-1-hq$ 段で $z$ に着く集合は $0\le h\le(N-1)/q$ で互いに素である。$z$ は二度現れない。各十分大きい段で逆数和は同じ下界 $\gg1/z$ を持つから $w_C>0$。

**流束による同定。** $J(x)=h_{k(x)-1}(x)$ とする。総手数を足した作用素も同じ文字で書く。$\sum_{i\ge1}\overline\beta_i(x)=J(x)-1/x$ で、固定 $x$ では有限和である。分解を足すと
$$
 \sum_{i\ge1}\overline g_i^0=(P_0-I)J .
$$
実際、$\overline g_1^0=(P_0-I)h_0-\overline\beta_1$、$i\ge2$ で $\overline g_i^0=P_0\overline\beta_{i-1}-\overline\beta_i$。固定 $y$ の全逆像で $\sum_{i}|\overline\beta_i(x)|\ll x^{\log_3 2-1}$ は和が有限なのでよい。合流類 $C$ または全体 $C$ で
$$
 w(C)=\lim_{X\to\infty}\sum_{x\in C,\ x\ {\rm odd}}
 J(x)\big(\mathbf1_{Ux\le X}-\mathbf1_{x\le X}\big). \tag{4}
$$
左辺は対応する $w_C$ の和。$e(x)=e$ は法 $2^{e+1}$ の一剰余。固定 $e$ の項は
$$
 \frac{d(C)}{2^{e+1}}\ln(2^e/3)+o(1).
$$
詳しくは、端点 $X$ と $(2^e X-1)/3$ の間の向き付き区間を取る。$j=\lfloor(\log_2 X)/2000\rfloor$ で $J(x)$ を $\rho_j(x)/x$ に替えると費用は $o(1)$。各 $i< k(x)$ について $L_i\le x$ なので (2)（M498）を有限個の倍区間に使い $i>j$ を足せばよい。法 $2^{e+1}3^j$ ごとの $C$ の割合は M257 により $d(C)+o(1)$ で一様。任意の固定倍率区間でも、倍区間を下に足し、残りの短い裾を全人数で抑えれば同じである。$\rho_j$ は非負で剰余平均1なので、有限分割で $1/x$ を上下から挟んで表示式が出る。全体なら中国剰余定理だけで足りる。

$e\ge E\ge3$ の残りで $X\le x<2^E X$ は $2^E\mid3x+1$。$2^r X\le x<2^{r+1}X$、$r\ge E$ では $Ux\le X$ なら $2^r\mid3x+1$。$r\le3\log_2 X$ までは同じ $\rho_j$ への置換の総費用が $o(1)$（倍区間が $O(\log X)$ 個）。剰余周期を数えると上界は $O(E2^{-E}+\sum_{r\ge E}2^{-r})+o(1)$。$3^j=o(X)$ なので各区間に少なくとも一周期分の長さがある。残りでは各倍区間の候補が $O(X)$ 個で $J(x)\ll x^{\log_3 2-1}$ より合計は $O(X^{1+4(\log_3 2-1)})=o(1)$。よって固定 $e$ の極限を足せる。$\sum_{e\ge1}2^{-e}e=2$ から (3) が出る。

## M503　二つの累積値

$R_n=2n^4 3^n$、$D_n^0$ は M498 (1)。次の量では、二行で**同じ終点上限**を用いる。
$$
 A_n(s)=\sum_{y<R_n,u\le s}D_n^0(y,u),\qquad
 K_n(s)=2A_n(s)-A_n(s-1),\quad
 \chi(j)=\mathbf1_{j\ge0}+\mathbf1_{j=0}.
$$
M500 (4) から、全ての整数 $s$ で一様に
$$
 K_n(s)=\sum_{C,l\le n,a}F_C^0(l,a)\,\chi(s-s_{n-l}-a)+o(1). \tag{5}
$$
ここで $s_j$ はその類の軌道の総手数。自明周期では $y_0=1$ とし $s_j=2j$。非自明周期なら
$$
 P/q=\frac1q\sum_{y\ {\rm odd\ on\ cycle}}\log_2(3+1/y)
 \le\log_2(10/3).
$$
逃走なら $s_j=\alpha j+\log_2(y_0/y_j)+\sum_{i<j}\log_2(1+1/(3y_i))\le\alpha j+O_C(1)$（M509）。従って (1) の範囲で固定ラベルごとの $\chi$ は自明周期で0、他で1に近づく。絶対総和可能性から
$$
 \lim K_n(s)=\sum_{C\ne C_1}w_C,\tag{6}
$$
$C_1$ は1の合流類。周期数の有限性も逃走の速さの仮定も不要。

## M504　次の一ビットの符号が出る理由

$S_j(x)$ は奇数始点の第 $j+1$ 奇数が現れる時刻。$r=S_{n-1}(x),\ e=e(U^{n-1}x)$ とし、$I_i=\mathbf1_{U^ix<R_n}$。幾何分布の累積 $F(k)=\Pr(G\le k)$ は $2F(k)-F(k-1)=\mathbf1_{k\ge1}$ を満たす。従って
$$
 K_n(s)=\sum_{x\ {\rm odd}}\frac{ I_n\chi(s-r-e)-I_{n-1}\mathbf1_{r<s}}x.
$$
$K_n(s)=B_*(s,n)+J_n(s)$ と分ける。ここで
$$
 \begin{aligned}
 B_*&=\sum_{x\ {\rm odd}}\frac{I_{n-1}}x
    \mathbf1_{q_s(x)=n}(2\mathbf1_{T^s x\ {\rm odd}}-1),\\
 J_n&=\sum_{x\ {\rm odd}}\frac{I_n-I_{n-1}}x\chi(s-r-e).
 \end{aligned} \tag{7}
$$
実際 $q_s=n$ は $r<s\le r+e$。$s=r+e$ なら正、$r<s<r+e$ なら負。等号の扱いは重要である。

## M505　始点上限を $2^s$ にする

以下 $n\ge2,\ n\le s\le 3n$。$\pi_j(r)=\Pr(S_j=r)$ は独立ギャップの総和分布で、$\sup_r\pi_j(r)\ll1/\sqrt j$。時刻 $r$ までのギャップを一つ固定すると始点は法 $2^{r+1}$ の一剰余になる。これは $T$ の長さ $r+1$ のパリティ語と剰余の全単射による。各接頭語を持つ $x$ と $x+2^k$ は $k$ 手目で奇数差 $3^{q_k}$ を持つので、帰納的にこの全単射が分かる。語数は $2^r\pi_{n-1}(r)$。

ある語で $U^{n-1}x=3^{n-1}2^{-r}x+B_{n-1}^{\rm rev}$、$0\le B_j^{\rm rev}\le(3/2)^j-1$。後者は全ギャップを1に替えた上界。従って $I_{n-1}$ は $x<X_0$ と同値で
$$
 X_0=6n^4 2^r(1-B_{n-1}^{\rm rev}/R_n)\asymp n^4 2^r .
$$
$r<s$ で $q_s=n$ に限ると $r+1,\ldots,s-1$ は全て偶数。従って一語ごとに法 $2^s$ の一剰余である。間隔 $D$ の等差列における $[a,b)$ の逆数和は $D^{-1}\ln(b/a)+O(1/a)$。区間の向きと端点を許し誤差の分母は小さい方を使う。よって上限 $X_0$ を $2^s$ に替える費用は一語につき
$$
 \ll 2^{-s}(1+\ln n+s-r)+n^{-4}2^{-r}.
$$
$r<s$ を足して
$$
 |B_*-B(s,n)|\ll(1+\ln n)/\sqrt n+n^{-4}. \tag{8}
$$
長い最後のギャップで区間が剰余周期より短い場合を第2項が覆う。

## M506　上限をまたぐ項

$r+e\le s$ となる最後のギャップまで指定すると法 $2^{r+e+1}$ の一剰余になる。$I_n$ に対応する上限は
$$
 X_1=2 n^4 2^{r+e}(1-B_n^{\rm rev}/R_n).
$$
従って一語ごとの $I_n-I_{n-1}$ による逆数和は、符号を含め
$$
 \frac{e\ln2-\ln3}{2^{r+e+1}}
 +O(2^{-r}n^{-4}).
$$
誤差は二つの端点と対数の中の補正を含む。$r$ ごとに $e$ は高々 $3n$ 個。各語の絶対誤差を足しても $O(n^{-3})$ で済む。従って独立ギャップの $S_{n-1}$ と独立な $G$ を用い
$$
 J_n(s)=\frac12\mathbb E[(G\ln2-\ln3)\chi(s-S_{n-1}-G)]+O(n^{-3}).
$$
$\chi$ を $\mathbf1_{S_{n-1}\le s}$ に替える費用は $\ll\mathbb E(1+G)^2/\sqrt n$。中心極限定理と連続な極限分布への一様収束により
$$
 J_n(s)=\kappa\Phi((s-2n)/\sqrt{2n})+o(1). \tag{9}
$$
よって (6)–(9) で (1) と (2) を得る。(2) だけなら Chebyshev の不等式で十分であり、正規近似を用いない。

## M507　両側の判定と計算範囲

(3) の正値だけで次が言える。
$$
 \text{全て1に至る}\quad\Longleftrightarrow\quad
 \liminf_{m\to\infty} B(9m,5m)\le0 .
$$
$t=2n-\lfloor c\sqrt{2n}\rfloor$、固定 $c>0$ なら $B(t,n)\to\kappa(1-d_1-\Phi(-c))$。従って中心付近の負値だけからは反例を排除できない。特に $2n-s\to\infty$ かつ $2n-s=o(\sqrt n)$ では極限は $\kappa(1/2-d_1)$ である。

また $\theta=n/s$ を $(1/2,1)$ のコンパクト部分に固定して動かす。$H_2$ は二進エントロピー。$x<2^s$ の代わりに $x<2^{s H_2(\theta)}$ までに限っても誤差は $O(1/\sqrt s)$ である。寄与点が $\binom{s-1}{n-1}\ll 2^{sH_2(\theta)}/\sqrt{s}$ 個しかないからである。これは有限計算を多項式時間に変えるものではない。

## M508　小さい幅の変動と非自明周期の切り分け

(5),(7)–(9) は $n\le s\le 3n$ で一様である。従って $s-\alpha n\to+\infty,\ 2n-s\to+\infty$、$s/n\to\alpha$ なら、各固定周期は $P/q>\alpha$ のため寄与が消える。全ての逃走類は寄与を保つ。すなわち
$$
 \boxed{\lim B(\lfloor\alpha n+\sqrt n\rfloor,n)=\sum_{C\ {\rm escape}} w_C.}\tag{10}
$$
(2) と (10) の差が非自明周期類の重みの合計となる。さらに $\alpha<a<2$ とし、$s_\pm=\lfloor an\pm\sqrt n\rfloor$ では
$$
 \lim_{n\to\infty}\{B(s_+,n)-B(s_-,n)\}
 =\sum_{C\ {\rm cyclic},\ P_C/q_C=a}w_C .
$$
固定した各周期の $s_j-(P_C/q_C)j$ は有界だからである。両方の $\sqrt n$ はどちらも無限大へ行く任意の正の $o(n)$ に替えられる。$a=\alpha$ の左側では逃走速度が未知なので同じ議論をしない。ただし (10) の時刻を $\lfloor\alpha n\rfloor$ まで下げてもよい。逃走なら $y_j\to\infty$ なので $s_j-\alpha j\to-\infty$、従って各固定ラベルはこの時刻を下回る。

## What this result does not prove

(2) の左辺が0になる独立な上界は未証明。各語の次のビットが無条件に公平であっても、最小正代表を選び逆数で重みを掛けると対称性は失われる。有限の $B$ が正または負というだけでは結論できない。非自明周期と非周期逃走はともに未排除である。
