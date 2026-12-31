# M531–M534　中央から離れた奇数回数で、各周期点の正の重みを得る

2026-12-31。一般証明案、OPEN、独立数学監査前。proves_collatz=false。

短縮写像 $T$、奇数写像 $U$、ギャップ $e$、総手数 $S_j$、時刻 $s$ より前の奇数回数 $q_s$ は [M498–500](../transport-profile-20261231/TRANSPORT_JA.md) と [M502–508](../transport-profile-20261231/SLICE_JA.md) の通り。以下の $\log$ は底2。$\alpha=\log 3,\ a_0=\log(10/3)$ とし
$$
 s/n\to a\in(a_0,2),\qquad
 D_n=2^s3^{-n},\qquad X_n=A_nD_n,\quad 0<A_n\le A<\infty,\quad |\log A_n|=o(n).
$$
$n,s$ は正整数。$z\ge3$ の各整数で、次の**正の和**を考える。
$$
 R_n(z)=\sum_{\substack{1\le x<X_n,\ x\ {\rm odd}\\ q_s(x)=n,\ T^s x=z}}\frac1x.
$$
周期を含む合流類 $C$ の周期点集合を $Z_C$、最小周期長を $P_C$、一周の奇数回数を $q_C$ とする。自明周期の類を除いた周期類全体を $\mathcal P'$ とする。[M502 (3)](../transport-profile-20261231/SLICE_JA.md) の $w_C$ を使う。主張は
$$
 \boxed{\quad
 \sum_{z\ge3}\left|R_n(z)-
  \sum_{C\in\mathcal P'}\frac{w_C}{2q_C-P_C}\,\mathbf1_{z\in Z_C}
 \right|\longrightarrow0.\quad} \tag{1}
$$
$P_C/q_C\le a_0$ より右の比較列は絶対総和可能である。$w_C$ の正値には M235、自然密度との換算には M257 が必要だが、輸送成分の合計を $w_C$ と定義すれば (1) 自体にこの二命題は使わない。

[plasma-ai L15526](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index.md) は一つの奇数回数での符号付き逆数和、[L15527](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index.md) は中央の正の重み、[L15696](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_index.md) は中央で接尾語の制約を付ける正の和を扱う。[L15694](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_index.md) は中央から平方根程度ずらした二つの奇数回数で終点別の差を使う。本稿の比較点は中央から線形に離れた一列で、全終点 $z\ge3$ への到着をそれぞれ $1/x$ で数えた絶対値和の極限である。先行性は主張しない。

## M531　切断が終点を制限する

$U$ の奇数列を $x_j=U^j x$、$L(v)=\log(1+1/(3v))$ と書く。
$q_s(x)=n$ なら
$$
 y=x_{n-1},\qquad d=s-S_{n-1}(x),\quad 1\le d\le e(y),\qquad
 z=(3y+1)2^{-d}.
$$
逆も成立する。積を取ると
$$
 \log z=\log(x/D_n)+\sum_{j<n}L(x_j). \tag{2}
$$
[M509 (1)](../transport-profile-20261231/CYCLE_JA.md) により重複しない奇数上の軌道区間で $\sum L\le K=307$。奇数の間に偶数を戻した区間も重複しないためである。$x<X_n$ で $x_0,\ldots,x_{n-1}$ が全て異なるなら $z\le Z_0:=\max(3,A2^K)$。

重複すれば $z$ は周期点。奇数周期 $q$ が $\sqrt n$ 以上なら、入るまでと最後の端数を別にして $\sum L\le K(2+n/q)$。$q<\sqrt n$ なら周期の最小奇数 $m$ に対し $\log m\le\log z\le\log A+K+n/m$ なので $m=O_A(n)$。各ギャップの途中も最初の奇数操作以外は減るため $z\le 2^q m$。従ってある定数 $B>0$ を取れば許容される全ての $z\ge3$ は
$$
 Z(n)=\{3\le z\le Z_0\}\ \cup\ \{3\le z\le2^{B\sqrt n}: z\text{ は周期点}\}
 \tag{3}
$$
に含まれる。$Z(n)$ は証明内だけで使い、検査する和の定義には使わない。

## M532　正の上界と各成分の一様な費用

始点上限を外して終点だけを制限した列を $R_n^+$ とする。$N=n-1$ とおけば M498 の記号で
$$
 R_n^+(z)=\mathbf1_{z\in Z(n)}
 \sum_{\substack{y\ {\rm odd},\ 1\le d\le e(y)\\ (3y+1)/2^d=z}}
 M_N^0(y,s-d),\qquad 0\le R_n(z)\le R_n^+(z).
$$
$\beta_0=H$、$g_i=g_i^0$ と置き、M499 (3) を畳み込みに代入する。
$$
 M_N^0=\sum_{h=0}^{N} Q^{N-h}\beta_h+
 \sum_{i=1}^N\sum_{j=0}^{N-i} Q^{N-i-j} P_0^j g_i . \tag{4}
$$
$Q^r$ が加える独立ギャップの総和分布を $\pi_r$ とし $\pi_0=\delta_0$。成分 $g_i(v,u)$ は $v$ が正奇数、$u\ge0$ である。

### 最初の和と大きな添字

最初の和の寄与の絶対値和は $o(1)$。実際、$\sum_u|\beta_h(y,u)|\le 2^{h+1}/y$ で、$h\ge1$ なら $y\ge 2\cdot3^h$。一つの終点 $z$ で $y=(2^d z-1)/3\ge3^h$ の $1/y$ を $d$ について足すと $O(3^{-h})$。従って $h\ge\varepsilon n$ の費用は $O(2^{B\sqrt n}(2/3)^{\varepsilon n})$。$h<\varepsilon n$ では $\pi_{N-h}(s-d-u)$ の引数が $s$ 以下で、$s/n\to a<2$ より $\varepsilon$ を十分小さく取れば独立ギャップの指数尾が使える。よって先の等比級数の評価を $h=0$ にも適用して結論を得る。

第二の和では任意の固定 $\varepsilon>0$ と $D>0$ で
$$
 \sum_{i+u+\log v>\varepsilon n}|g_i(v,u)|\ll_{\varepsilon,D} n^{-D}. \tag{5}
$$
実際 M499 で大きい $i$ の尾は既知。また $\sum_{v,u}2^{(u+\log v)/2}|g_i(v,u)|\le C^i$ をある定数 $C$ で示せば、$i\le\varepsilon' n$ に指数評価が使える。$f_i$ は $v<2\cdot3^i$ に載り、絶対値は $M_i^1+QM_{i-1}^1\le 2\cdot3^i\pi_i(u)/v$ 以下。これには M499 で $|\beta_{i-1}|\le M_{i-1}^1+Q M_{i-2}^1$ を用いればよい。$\sum_u2^{u/2}\pi_i(u)$ は有限定数の $i$ 乗である。残る $(P_0-P_1)\beta_{i-1}$ は親 $(x,t)$ ごとに係数 $1/(3x+1)$ を掛け、$u+\log v=t+\log(3x+1)$ である。同じ上界を親に使うと $\sum_{x\ge1}x^{-3/2}<\infty$ で終わる。$i=1$ の親は $H$ とする。

### 一つの $g_i(v,u)$ の寄与

$v_j=U^jv$、$z_{j,d}=(3v_j+1)/2^d$、$k=N-i$ と置く。係数を外した正の列は
$$
 \sum_{j=0}^k\sum_{1\le d\le e(v_j)}
 \mathbf1_{z_{j,d}\in Z(n)}
 \pi_{k-j}(s-u-S_j(v)-d)\,\delta_{z_{j,d}} . \tag{6}
$$
固定 $j$ で $d$ について足しても1以下なので (5) の部分を除く費用は $o(1)$。以下 $i+u+\log v\le\varepsilon n$ とする。$z_{j,d}\ge3$ なら $v_0,\ldots,v_j$ はどれも3以上。よって
$$
 S_j(v)+d\le a_0(j+1)+\log v .
$$
$a>a_0$ より、$k-j\le\varepsilon n$ なら小さい固定 $\varepsilon$ で $\pi_{k-j}$ の引数は $c n$ 以上（$c>2\varepsilon$）。指数尾でこの範囲の費用は一様に指数的に小さい。

残りでは $r=k-j\ge\varepsilon n$ で、$r\le t\le3n$ に対し
$$
 \pi_r(t)=2^{-t}\binom{t-1}{r-1}
 \le C_\varepsilon n^{-1/2}\exp(-c_\varepsilon(t-2r)^2/n).
$$
例えば二項分布の中心からの隣接比を掛けて得られる。$t<r$ なら質量は0。$t=s-u-S_j(v)-d$ とすると
$$
 t-2r=H_j+\log z_{j,d},\quad
 H_j=s-u-2k-\alpha-\log v+(2-\alpha)j-\sum_{h=0}^j L(v_h).
$$
$H_{j+1}-H_j\ge 2-a_0>0$ は1に至るまで成り立つ。$b=B\sqrt n$ として $0\le\log z_{j,d}\le b$ とできる。$I$ を連続する添字区間とすれば
$$
 \sum_{j\in I}\#\{d:1\le d\le e(v_j),\ z_{j,d}\in Z(n)\}\le 2|I|+2b. \tag{7}
$$
実際、$h_j=\min(\log v_j,2b)$ として各項は $2+h_j-h_{j+1}$ 以下である。該当する $d$ があれば $v_{j+1}\le2^b$ であり、$\log v_j\le2b$ なら $e(v_j)\le2+\log v_j-\log v_{j+1}$、それを超す場合は $z_{j,d}=2^{e(v_j)-d}v_{j+1}$ より個数は $b+1$ 以下。該当しない場合も $v_{j+1}\le2v_j$ なので右辺は非負。

$H_j$ を幅 $\sqrt n$ の区間に分ければ、一つの区間の $j$ は連続して $O(\sqrt n)$ 個以下。従って (7) とガウス上界により (6) の総質量は $O(1)$、定数は $i,v,u,n$ と周期長に一様。これで固定された有限個の $g_i(v,u)$ を残して、除いた部分を絶対総和で抑えられる。

## M533　一つの周期点の係数と上限の復元

**固定した成分。** (6) のうち固定した $j,d$ は極限0である。$v$ が逃走する場合は $Z(n)$ のうち $z\le Z_0$ にしか着けず、重複がないので該当は有限個。自明周期へ行く場合も $z\ge3$ に着くのは有限個である。

$v$ が非自明周期へ入るとする。$P=P_C,\ q=q_C,\ \gamma=P/q$ とする。十分先では各周期点 $z$ に着く $(j,d)$ が、$d$ は一つに固定、$j$ は公差 $q$ の一つの等差列、として現れる。周期に入る途中での端数は有限個である。一周で増える $S_j(v)$ は $P$ なので、この列の上では $S_j(v)+d=\gamma j+c_z$。従って $r=k-j$ とすれば $\pi_r$ の引数は
$$
 t=\gamma r+(2-\gamma)r_*,\qquad
 r_*=\frac{s-u-\gamma k-c_z}{2-\gamma},\qquad
 r_*/n\to(a-\gamma)/(2-\gamma)\in(0,1).
$$
$|r-r_*|\le H\sqrt{r_*}$ に固定 $H$ で限れば、Stirling の公式から一様に
$$
 \pi_r(t)=\frac{1}{\sqrt{4\pi r_*}}
 \exp\!\left(-\frac{(2-\gamma)^2(r-r_*)^2}{4r_*}\right)
 +o(n^{-1/2}).
$$
$H\to\infty$ で残りは M532 の上界によって消える。公差 $q$ のリーマン和の極限は
$$
 \frac1{q(2-\gamma)}=\frac1{2q-P}.
$$
これは固定成分ごとに有限個の周期点と有限個の過渡点しかない場合の結論である。従って (6) は絶対値和で収束する。M532 の一様性と M499 の絶対総和を用いて全成分を足し、$\sum_{v\in C,i,u}g_i(v,u)=w_C$ より (1) の $R_n^+$ 版を得る。

**始点上限の復元。** 周期上の固定奇数 $y>1$ では
$$
 M_N^0(y,t)\longrightarrow w_C/(2q-P)
 \qquad(t/N\to a).
 \tag{8}
$$
実際 $R_N^+(y)$ で観測時刻を $t$ とすると、奇数に着地する条件はちょうど $S_N=t$ なので左辺と一致する。ここで $y$ は周期点のため (3) の集合にやがて入る。

固定周期点 $z\ge3$ について考える。過去の奇数 $y$ が周期外から最後のギャップで $z$ に入る寄与は $o(1)$。実際、(6) で $v_j$ が周期外である項だけを選べば、固定 $v$ で周期点への最後の進入は高々一つの $j$ にしかない。M532 と同じ優収束が使え、$\beta$ 項も同じ絶対上界でよい。

残る場合、直前の周期奇数 $y$ とそこからの $d$ は一つに決まる。$x\ge X_n$ という余分な始点には (2) より $\sum_{j<n}L(x_j)\le\log z-\log A_n$ が必要である。$\Delta=P-\alpha q>0$ が一周の $L$ の和なので、$y$ への初到達後、時刻 $N$ までに終えた周回数は
$$
 h_n=1+\left\lfloor\max(0,\log z-\log A_n)/\Delta\right\rfloor=o(n)
$$
未満に限られる。そのような始点の全質量は $t=s-d$ として
$$
 M_N^0(y,t)-M_{N-h_nq}^0(y,t-h_nP).
$$
後項は $h_n$ 周以上を終えたものを厳密に数える。両項の極限は (8) で一致する。よって各固定周期点で $R_n^+(z)-R_n(z)\to0$。他の点でも $0\le R_n(z)\le R_n^+(z)\to0$。比較列の質量の大部分を持つ有限集合に限ってから補集合を $R_n^+$ で抑えれば (1) が出る。ここでは個々の周期ごとにしか有界でない周回数を、全周期へ一様には適用していない。

## M534　正の和だけでの判定と有限の反例証人

(1) の全奇数、全偶数でそれぞれ足した極限を $O,E$ とすれば
$$
 O=\sum_{C\in\mathcal P'}\frac{q_C w_C}{2q_C-P_C},\qquad
 E=\sum_{C\in\mathcal P'}\frac{(P_C-q_C)w_C}{2q_C-P_C}.
$$
従って $O-E=\sum_{C\in\mathcal P'}w_C$。$z=1,2$ の寄与はこの式に含めていない。さらに $z\equiv3\pmod4$ に限った正の和は、$q_{s+2}(x)=n+2$ と同値な追加条件を課すことで得られる。各周期で奇数に続く奇数の個数を $m_{11}(C)$ とすると
$$
 \lim\sum_{z\equiv3\bmod4} R_n(z)
  =\sum_{C\in\mathcal P'}\frac{m_{11}(C)}{2q_C-P_C}w_C
  \ge\sum_{C\in\mathcal P'}w_C .
$$
一周の中で次が偶数である奇数は $P_C-q_C$ 個以下だからである。

特に $A_n=2^{-K-1}$、$s=9m,\ n=5m$ とする。$x<X_n$、$q_s(x)=n$ なら、(2) によって最初の $n$ 個の奇数の中に重複が必要である。従って **$T^s x\ge3$ を満たす候補を一つでも得れば、その時点で非自明周期の存在が確定する**。逆に非自明周期が存在すれば M502 の正値により十分大きい全ての $m$ で候補がある。$T^s x\equiv3\bmod4$ とより強く指定しても同じである。これは [M304](../critical-moments-20261230/WITNESS_JA.md) の中央付近の二時刻判定と関連し、ここでは中央から線形にずらして各終点の極限係数まで取った。

## What this result does not prove

[M539](CERT_JA.md) により係数 $1$ でも $z\ge3$ の候補から周期を抽出できるが、候補が存在しないことは未証明である。$z=1,2$ を含む絶対値和の極限、逃走の排除、論文の優先性は主張しない。
