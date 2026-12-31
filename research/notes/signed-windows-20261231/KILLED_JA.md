# M535–M538　小さい奇数をまだ通らない部分の一様な打消し

2026-12-31。一般証明案、OPEN、独立数学監査前。proves_collatz=false。

[前稿の二座標の分解](../transport-profile-20261231/TRANSPORT_JA.md) と [最小正代表の評価](../transport-profile-20261231/JUMPS_JA.md) から出発する。M520 の密度の式、合流類の存在や正値、最終挙動に関する仮定はいずれも使わない。以下は全て正の整数。$T$ は短縮写像、$e(x)=v_2(3x+1)$、$Ux=(3x+1)/2^{e(x)}$ は奇数上の写像、$S_j(x)=\sum_{0\le i<j} e(U^i x)$、$q_s(x)=\#\{0\le i<s:T^i x\text{ が奇数}\}$。$\alpha=\log_2 3$。

### 主張

実数 $Y\ge2$、整数 $n\ge1$ とする。$U^0x=x$ も検査する。
$$
 F_n^Y(t)=\sum_{\substack{x\ {\rm odd},\ S_n(x)=t\\
 U^0 x,\ldots,U^{n-1}x>Y,\ U^nx\le Y}}\frac1x,\qquad
 \pi_n(t)=2^{-t}\binom{t-1}{n-1}\ \ (t\ge n)
$$
と置き、$t<n$ では $\pi_n(t)=0$ とする。上の式で $U^0x,\ldots,U^{n-1}x>Y$ は全点が $Y$ より大きいことを表す。$\|\cdot\|_1$ は絶対値和。任意の $A>0$ で
$$
 \boxed{\sup_{n\ge1}\left\|F_n^Y(t)-
 \tfrac{\ln2}{2}\left(\frac tn-\alpha\right)_+\pi_n(t)\right\|_1
 \ll_A(1+\ln Y)^{-A}.} \tag{1}
$$
すなわち、各奇数手数を一つ固定した初通過の総手数分布を近似する。誤差は奇数手数に一様である。

前稿の和を到達前の経路だけに限る。
$$
 B^Y(s,n)=\sum_{\substack{1\le x<2^s,\ x\ {\rm odd},\ q_s(x)=n\\
 U^0 x,\ldots,U^{n-1}x>Y}}\frac{2\mathbf1_{T^s x\ {\rm odd}}-1}{x}
$$
とし $s<n$ では0。最後の奇数入力までは検査するが、その次の奇数 $U^n x$ の大小を条件にしない。$\Delta_s f=f(s)-f(s-1)$ として $2\le Y\le 2^n$ なら
$$
 \boxed{
 \sup_s|B^Y(s,n)|\le
 \sum_{s\in\mathbb Z}|\Delta_s B^Y(s,n)|
 \ll_A(1+\ln Y)^{-A}.} \tag{2}
$$
奇数回数に対して全ての時刻を同時に扱う。特に $Y$ を任意に遅く無限大にしてよい。符号を外した上界ではない。

## M535　独立歩行の式と短い逆語

独立に $\Pr(G_i=g)=2^{-g}\ (g\ge1)$、$S_j=\sum_{i=1}^j G_i$、$W_j=S_j-\alpha j$ とし、$W_0=S_0=0$。$S_j(x)$ と $S_j$ を区別する。$S_n$ の法は $\pi_n$。独立模型での初通過質量を
$$
 F_n^\infty(t)=\frac{\ln2}{2}\mathbb E\left[
 \mathbf1_{S_n=t}\left(W_n-\max_{0\le j<n}W_j\right)_+
 \right]
$$
と置く。これは (1) の比較項に正確に等しい。

実際 $t\le\alpha n$ なら両辺とも0。$t>\alpha n$ とし $D_i=\max_{0\le j\le i}W_j-W_i$ と置く。最大値の増分は
$G_n-\alpha +D_n-D_{n-1}$。総和 $S_n=t$ の条件の下でも各 $i\le n$ の最初の $i$ 個は逆順に読めるので、$D_i$ の条件付き平均は $-\min_{0\le j\le i}W_j$ の条件付き平均に等しい。$W_n>0$ より最小値は最後の一手で変わらない。残る $\mathbb E[G_n\mid S_n=t]=t/n$ が望む式を与える。

$K=\lfloor\log_2 Y\rfloor$ とする。絶対定数 $\delta,c>0$ で
$$
 1\le n\le \delta K\quad\Longrightarrow\quad
 \|F_n^Y-F_n^\infty\|_1\ll \exp(-cK). \tag{3}
$$
固定した正のギャップ語 $(g_1,\ldots,g_n)$、総和 $t$ を考える。始点は法 $2^{t+1}$ の一剰余になる。実際、$t$ 手目の入力の奇数性まで指定している。$U^j x=2^{-W_j}x+b_j$ と書くと $0\le b_j\le(3/2)^j-1$。この語からの質量は
$$
 \max_{0\le j<n}2^{W_j}(Y-b_j)<x\le2^{W_n}(Y-b_n)
$$
での逆数和である。$t\le K/2$ なら $(3/2)^n/Y$ は指数的に小さい。左端は $Y$ 以上。単調積分と一剰余での和の差は $O(1/Y)$ で、空区間も許せば主項は
$$
 \frac{\ln2}{2^{t+1}}\left(W_n-\max_{j<n}W_j\right)_+
 +O(2^{-t}(3/2)^n/Y).
$$
各端点の対数誤差を最大値と正部分に移した。全語の数は $t\le K/2$ で $2^{K/2+1}$ 以下、各語の $2^{-t}$ の総和は1以下である。

残る $t>K/2$ では、最後のギャップが非常に長くても初通過の条件から $U^{n-1}x>Y$。$y=U^n x$ とすれば
$$
 \frac{b_n}{y}=\frac{3b_{n-1}+1}{3U^{n-1}x+1}
 \le\frac{3(3/2)^n+1}{3Y}\le\frac12
$$
が十分大きい $K$ で成り立つ。よって最初の一項の逆数は $2\cdot3^n2^{-t}$ 以下である。上限は $x\le 2^t Y$、下限は $x>Y$ なので、以後の積分も使えば寄与は $O((3^n+t+1)2^{-t})$。独立模型の一語の質量は $O((t+1)2^{-t})$。$\mathbb E2^{S_n/2}=(1+\sqrt2)^n$ から $t>K/2$ を足しても指数的に小さい（例えば $\delta=1/100$）。これで (3) が従う。

## M536　初通過質量の一段差を全ての深さで抑える

ここから M498–499 の $H,P_0,Q,\beta_i,g_i^0$ を使う。$P=P_0,\ g_i=g_i^0$ と略記し、$\beta_0=H$ とする。$L$ は $x>Y$ の指示関数を掛ける作用素、$R=LPL$、$E=(I-L)PL$。$E$ の後で終点を足す作用素を $E_*$ と書く。総手数の座標に対する幾何畳み込みは $Q$ のまま。$M_j=R^jLH$、$D_0=LH$、$D_j=M_j-QM_{j-1}$ と置く。$D_j=R D_{j-1}$ は $j\ge2$ で成立し、初段を直接計算した上で
$$
 D_j=L\beta_j+\sum_{i=1}^j R^{j-i}(Lg_i-h_i),\qquad
 h_i=LP(I-L)\beta_{i-1}. \tag{4}
$$
特に $D_1=L(P-Q)H-LP(I-L)H$。$F_n^Y=E_*M_{n-1}$ であり、$F_0^Y=0$ の規約で
$$
 a_n^Y:=F_n^Y-QF_{n-1}^Y=E_*D_{n-1}\qquad(n\ge1).
$$
これらの和は各総手数で有限。以下の評価は全ての手数を足してからも有限であることを示す。

任意の $A>0$ と固定 $\eta>0$ について
$$
 \boxed{\sum_{n>\eta K}\|a_n^Y\|_1
       \ll_{A,\eta}(1+K)^{-A}.} \tag{5}
$$

**第一項。** $\|E_*L\beta_j\|_1$ は $j\ge1$ で $\ll_D j^{-D}$（任意の $D$）。実際、$2^rY<x\le2^{r+1}Y$ の $0\le r\le3j$ では M498 (2) を使う。$x\ge L_j=2\cdot3^j$ に限ればよく、区間の端を含む場合は定数個の倍区間で覆う。$r>3j$ では $Ux\le Y$ から $2^r\mid3x+1$、従って $O(Y)$ 点。M499 の $\sum_u|\beta_j(x,u)|\le 2^{j+1}/x$ を用いると費用は $O(2^{j-r})$。$j=0$ では同じ後半の方法で $O(1)$。

**大きい位置からの項。** M499 の $f_i$ の台は $x<L_i=2\cdot3^i$ なので、その $x>Y$ の部分は $i\gg K$ に限られる。$g_i-f_i=(P_0-P_1)\beta_{i-1}$ を全て足した絶対値和は $Ux>Y$ なら $x>Y/2$ と $1-t(x)\le1/(3x)$ より
$$
 \sum_i\|L(g_i-f_i)\|_1
 \ll\sum_{x>Y/2}x^{-2}\left(1+\sum_{j\ge1,\ L_j\le x}2^j\right)
 \ll Y^{\log_3 2-1}.
$$
ゆえに $\sum_i\|Lg_i\|_1\ll_A(1+K)^{-A}$。任意の絶対総和可能な $L$ 内の符号付き列 $p$ に対し
$$
 \sum_{r\ge0}\|E_*R^r p\|_1\le\|p\|_1 . \tag{6}
$$
各出発点ごとに最初の脱出は高々一回だからである。同じ成分を深さの個数倍する必要はない。

**下から入る項。** $h_i$ は $x\le Y<Ux$ の点から来る。従って $x\ge(2Y-1)/3$。M498 (2) と $\beta_{i-1}$ の台から $i\ge2$ で $\|h_i\|_1\ll_D i^{-D}$、$i=1$ でも $O(1)$。大きい $i$ には (6) を使える。
$k=\lfloor\min(\eta,1)K/4\rfloor$ とする。十分小さい定数 $\epsilon>0$ に対し $i\le\epsilon k$ から $n>\eta K$ での脱出に寄与するには、$Ux,\ldots,U^k x$ が全て $Y$ より大きいことが必要である。途中の偶数はその次の奇数以上なので $T^kx>Y$。一方、
$$
 T^k x\le 3^{q_k(x)}2^{-k}Y+(3/2)^k .
$$
従って十分大きな $k$ では $q_k(x)>3k/5$ が必要である。パリティ語の全単射と二項尾から、$x\le Y$ でこの条件を満たすものは $O(Y2^{-\lambda k})$ 個、ある絶対定数 $\lambda>0$。$2^k\le Y$ を用いた。各点の重みは高々 $O(2^i/Y)$ なので $\epsilon<\min(\lambda/2,1/2)$ なら、小さい $i$ からの寄与は指数的に小さい。$\epsilon k<i$ の部分は任意冪で小さい。これと (6) で (5) を得る。まったく同じ生存条件と M499 の評価から
$$
 \sup_{j\ge K}
 \left\|D_j-L\beta_j\right\|_1\ll_A(1+K)^{-A}. \tag{7}
$$
ここでは $n$ についての和を取らず、$j$ を固定して上限を取る。

## M537　任意の深さへの一様移送

$F_0^\infty=0$ と置き $a_n^\infty=F_n^\infty-QF_{n-1}^\infty$ とする。$n\ge1$ で
$$
 Z_n(t)=\frac{\ln2}{2}\left(\frac tn-\alpha\right)\pi_n(t)
 =\frac12\sum_{g\ge1}2^{-g}(g\ln2-\ln3)\,\pi_{n-1}(t-g),
 \qquad \pi_0=\delta_0 .
$$
最後は $S_n=t$ の下での交換可能性。$Z_n=QZ_{n-1}$（$n\ge2$）であり、$F_n^\infty=(Z_n)_+$。独立な幾何変数の下側大偏差から $\|F_n^\infty-Z_n\|_1\ll e^{-cn}$。ゆえに $n\ge2$ で $\|a_n^\infty\|_1\ll e^{-cn}$。M535 (3) を $n\le \delta K$、M536 (5) を $n>\delta K$ に使うと
$$
 \boxed{\sum_{n\ge1}\|a_n^Y-a_n^\infty\|_1\ll_A(1+\ln Y)^{-A}.} \tag{8}
$$
$F_n^Y-F_n^\infty=\sum_{i=1}^n Q^{n-i}(a_i^Y-a_i^\infty)$ から (1) が出る。総和確率 $\pi_n$ を掛けた形は、整数ごとに異なる長い停滞時間を先に一様有界とみなすことで得ているわけではない。

詳しい終点別の一次補正は [M540](SHAPE_JA.md) に示す。

## M538　全時刻の隣接差を足す

$R_n=2^{4n}\cdot 2\cdot3^n$、$I_i=\mathbf1_{U^i x<R_n}$、$A_i=\mathbf1_{U^h x>Y\ (0\le h\le i)}$ とする。各 $n$ で二つの行には同一の上限 $R_n$ を使う。$n\ge2$ とし（小さい $n$ は定数に含める）、
$$
 \chi(j)=\mathbf1_{j\ge0}+\mathbf1_{j=0},\qquad
 K_n^Y(s)=\sum_{y<R_n,t}D_n(y,t)\chi(s-t).
$$
$Y\le2^n$ なら (7) が使え、M498 (2) で $L_n$ 以上 $R_n$ 未満の $O(n)$ 倍区間を足すと $\|\mathbf1_{y<R_n} D_n\|_1\ll_A(1+\ln Y)^{-A}$ である。$\Delta\chi=2\delta_0-\delta_1$ なので
$$
 \|\Delta_s K_n^Y\|_1\ll_A(1+\ln Y)^{-A}. \tag{9}
$$

$S_{n-1}(x)=r,\ S_n(x)=r+e$ とする。M504 のビットの恒等式を使うと
$$
 K_n^Y(s)=B_*^Y(s,n)+J_n(s)-\sum_t \chi(s-t)F_n^Y(t), \tag{10}
$$
$$
 B_*^Y(s,n)=\sum_{x\ {\rm odd}}\frac{A_{n-1} I_{n-1}}x
   \mathbf1_{q_s(x)=n}(2\mathbf1_{T^s x\ {\rm odd}}-1),\qquad
 J_n(s)=\sum_{x\ {\rm odd}}\frac{I_n-I_{n-1}}x\chi(s-r-e).
$$
実際、$A_n=A_{n-1}-\mathbf1_{\text{初通過が }n}$ で、初通過なら $I_n=1$。一方、$I_n\ne I_{n-1}$ では必ず $A_{n-1}=1$ である。途中で $Y$ 以下の奇数を通ると、$Ux\le 2x$ によってそれ以降 $n$ 手までの奇数は全て $2^nY<R_n$ だからである。従って $J_n$ は無制限の場合と同じである。

**始点の切断。** $B_*^Y-B^Y$ も同じく $Y$ の検査を外した $B_*-B$ に等しい。$I_{n-1}=0$ なら上の議論で $A_{n-1}=1$。$x\ge2^s$ で $q_s(x)=n$ なら、$0\le i<n$ で $S_i(x)\le s-n+i$ なので
$$
 U^i x\ge3^i2^{-S_i(x)}x\ge 2^n(3/2)^i .
$$
$i\ge1$ では $2^n$ を厳密に超え、$i=0$ でも $x$ は奇数だから超える。従って $x<2^s$ という条件の交換の誤差に、高い位置に限ったことによる追加項はない。

[M514 (3), M515 (5)](../transport-profile-20261231/JUMPS_JA.md) の証明で同じ終点上限 $R_n$ を使えば
$$
 \|B_*-B\|_1+\left\|\Delta J_n-(2\delta_0-\delta_1)* Z_n\right\|_1
 \ll_A n^{-A}. \tag{11}
$$
実際、上限を変えると同稿の $n^4$ が $2^{4n}$ に替わる。$h\le2n$ の交代級数の残余と $e\le2n$ の等差列の積分誤差の合計がそれぞれ $O(n2^{-4n})$ となる。$h,e>2n$ の尾は $O((3/4)^n)$、最小正代表と無限の交代和の差は $\ll\exp(-c(\ln n)^2)$ のままである。後者を除く部分では上限の比の対数が必要になるが、両行で同じ倍率を使うので比は変わらない。ここで $Z_n$ を $\kappa\pi_n$ に早い段階で取り替えないことが重要である。

(1) から $\|F_n^Y-Z_n\|_1\ll_A(1+\ln Y)^{-A}+e^{-cn}$。これを (9)–(11) と合わせれば (2) を得る。従って大きい始点だけに見える符号の偏りであっても、経路が途中で小さい奇数を通ったかどうかを分けると、通っていない部分は全時刻にわたって変動が小さい。

### M538 の系　浅い入口への還元

$B(s,n)$ は $B^Y(s,n)$ から高い位置の条件を外した和とする。そのうち $x>Y$ に限った部分を $B_{>Y}(s,n)$ と書く。$K=\lfloor\log_2 Y\rfloor$、$\delta=1/100$、$2\le Y\le2^n$ とする。$F_i^Y(y,t)$ を $F_i^Y(t)$ のうち $U^ix=y$ に限ったもの、$a_i^Y(y,t)=F_i^Y(y,t)-(QF_{i-1}^Y)(y,t)$ とする。$Q$ は $t$ のみに作用する。すると
$$
 B_{>Y}(s,n)=
 \sum_{\substack{1\le i\le \delta K,\ t\le K/2\\
                  \sqrt Y<y\le Y}}
 a_i^Y(y,t)\left\{
 \chi(s-t-S_{n-i}(y))-(\pi_{n-i}*\chi)(s-t)\right\}
 +\mathcal E(s),\qquad
 \|\Delta_s\mathcal E\|_1\ll_A(1+K)^{-A}.
$$
係数を得るために必要な始点は $Y<x\le Y^{3/2}$ だけである。残る長い軌道については、$\sqrt Y<y\le Y$ の点からの総手数を用いる。各点からの総手数が独立模型に近いという仮定はない。

実際、M536 (5) は終点 $y$ を足さずに $E_*$ を $E$ に置き換え、$\ell^1(y,t)$ を取っても成立する。(6) も脱出が高々一回であることだけに依存する。さらに、大きい $i$ への制限を取らず、(4) の三つの項に同じ評価を使えば $\sum_{i,y,t}|a_i^Y(y,t)|\ll1$。ここで $\sum_i\|h_i\|_1\ll1$、$\sum_j\|EL\beta_j\|_1\ll1$ を使う。

最初の通過が $j$ で $1\le j<n$ なら、M538 の始点の切断の議論から、符号が寄与する時刻には必ず $x<2^s$。したがって
$$
 B_{>Y}(s,n)-B^Y(s,n)=
 \sum_{1\le j<n,y,t}
 F_j^Y(y,t)
 \left\{\chi(s-t-S_{n-j}(y))
       -(Q\chi)(s-t-S_{n-j-1}(y))\right\}.
$$
$Q\chi(u)=\mathbf1_{u>0}$ を用いた。
$F_j^Y(y,\cdot)=\sum_{1\le i\le j}\pi_{j-i}*a_i^Y(y,\cdot)$
を代入して $j$ の順に相殺すれば、上記の式のうち $1\le i<n$ に広げて $y,t$ の追加制限を外したものが厳密に残る。波括弧の隣接差の絶対値和は高々6。$i>\delta K$ は終点付きの (5)、$B^Y$ は (2) で捨てられる。$i\le\delta K$ で $t>K/2$ の質量は M535 の末尾と同様に指数的に小さい。$QF_{i-1}^Y$ についても、$F_{i-1}^Y$ の総手数が $K/4$ を超えるか、追加ギャップが $K/4$ を超えるかに分ければよい。最後に $t\le K/2$ なら両方の項とも、寄与する実経路は総手数 $t$ 以下で $x>Y$ から $y\le Y$ へ至るため $y>x/2^t\ge x/\sqrt Y$。これで $y,x$ の範囲も従う。

### 比較先と適用範囲

[plasma-ai L14039](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index.md) では、時刻を固定して奇数回数を動かす符号和の差、二つの奇数回数による分離、合流類別の差の尾を扱う。[L14363](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index.md) は均衡した奇数回数で末尾二ビットを使い、始点の位置で周期と逃走の質量を分ける。[L13800](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index.md) の初通過は奇数回数の超過量の初通過である。[M281–282](../critical-moments-20261230/STOP_JA.md) は始点を一つの倍区間に限り、停止時の二つの手数などを保持する。本稿は下向きの実整数の初通過について、全ての奇数始点を逆数で足し、(8) は独立な一ギャップを足した直前の行との誤差を全深さで加算する。優先性は主張しない。

## What this result does not prove

(2) の補集合は小さい奇数の後の未来を含む。その符号は評価できていない。始点だけを $Y$ より大きくする場合や、最終値も含め全ての奇数が高い場合と、ここでの正確な条件を混同しない。$2^s/3^n$ などの別の始点上限を符号和の途中に入れると (10)–(11) で境界が変わる。追加の誤差評価なしでその形には適用できない。非自明周期と非周期逃走は未排除である。
