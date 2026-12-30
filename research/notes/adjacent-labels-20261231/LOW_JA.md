# M480　高さ制限付き逆木の全桁極限と初退出

2026-12-31。一般証明案、OPEN、独立数学監査前。proves_collatz=false。

[Fourier Wren, rStation 308 v1](https://rstation.ai/problems/collatz/papers/308) の定理1の平均定数と、定理2の三進剰余ごとの平均を出発点とする。ここでの主張は、三進の平均を先に取る操作を外し、Haar ほとんど全ての根と $L^p$ で極限を取れるというもの。同稿 §1 の初退出は圧縮語で定義されるので、一文字単位での初退出と区別する。優先性は未判定。

## M480.1　主張と定義

三進整数全体の Haar 確率を $\pi$ とする。逆語を根 $a$ から順に読み、$E(a)=2a,\ O(a)=(2a-1)/3$ は後者が三進整数になるときだけ進める。語の先頭 $i$ 文字に $O$ が $q_i$ 個あるとき
$$
 S_i=q_i\ln3-i\ln2,\quad g_i=e^{S_i},\quad g_0=1.
$$
空語も含めて語 $w$ の終値を $g_w$、合法な根の集合を $C_w$ とする。語を数えるので、同じ頂点に到達しうる語も区別する。$0<s\le1,\ A\ge1$ として
$$
 M_A(s,a)=\#\{w:a\in C_w,\ g_i\ge s\ (0\le i\le |w|),\ g_w\ge As\}.
$$
位置 $s/g_i$ の上限を1とし、最後だけ $1/A$ 以下に制限する。$M_1=M$。
$\mathcal E_s$ は $g_i\ge s$ が最後の一手で初めて破れる語の集合とする。最後は必ず $E$ である。二種類の前線の重みを
$$
 R_s^E(a)=\sum_{u\in\mathcal E_s}g_u\mathbf1_{C_u}(a),\qquad
 R_s^O(a)=\sum_{u\in\mathcal E_s}\sum_{r\ge0}g_{uE^rO}\mathbf1_{C_{uE^rO}}(a)
$$
と置く。後者は退出後初めての $O$ まで進めたもので、308 §1 の $R_s$ に等しい。実際、圧縮語の最後の $O$ の直後の位置が $2/3$ より大きいことは直前の位置が1より大きいことと同値。直前までの $E$ 列上で位置は増加する。

以下、期待値は公平な独立二文字列について取る。$D_i$ は $i$ 個目の $O$ の位置。
$$
 B_b=\sum_{i=1}^b3^{i-1}2^{-D_i},\qquad Z=\lim_{b\to\infty} B_b\ \text{（三進）},\qquad
 \rho_b(a)=3^b\Pr(Z\equiv a\bmod 3^b).
$$
$\rho$ は $Z$ の $\pi$ に対する密度で、[M229 (1)](../visitor-moments-20261230/MIXING_JA.md) より $\|\rho_b-\rho\|_1\ll_N b^{-N}$ が任意の $N>0$ で成立する。$\rho$ は $\pi$ ほとんど至る所で有限。
$$
 d=\ln2-\tfrac12\ln3>0,\qquad H=\sup_{i\ge0}g_i,\qquad
 c_A=\frac1d\mathbb E\min(A^{-1},H^{-1}).
$$
$H<\infty$ は確率1で成立し、$0<c_A\le1/(Ad)$。$c_1=4.122485597\ldots$ は 308 の定理1による。

$s\downarrow0$ のとき $\pi$ ほとんど至る所、かつ $1\le p<2$ の $L^p(\pi)$ で
$$
 \boxed{
 \sup_{A\ge1}\left|sM_A(s,\cdot)-c_A\rho\right|\longrightarrow0,\qquad
 R_s^E,\ R_s^O\longrightarrow\rho .
 } \tag{1}
$$
特に $sM(s,a)-c_1R_s^O(a)\to0$ が同じ意味で成立する。初退出についてはさらに、任意の $N>0$ で
$$
 \|R_s^E-\rho\|_1+\|R_s^O-\rho\|_1\ll_N (1+\ln(1/s))^{-N}. \tag{2}
$$
この速度を $sM_A$ の平均定数への収束に主張していない。

## M480.2　実数上の平均

$h=\ln(1/s)$ とし、逆語 $w$ に $q$ 個の $O$ があるとき
$$
 F_w(a)=3^q\mathbf1_{C_w}(a),\qquad C_w=\{a\equiv B_q(w)\bmod3^q\}.
$$
実際 $i$ 個目までの逆操作は $2^{D_i}3^{-i}(a-B_i)$ で、最後の合同はそれ以前の全てを含む。従って $\int F_w\,d\pi=1$。$\tau_h=\inf\{i:S_i<-h\}$ と置く。公平列では $\tau_h<\infty$ が確率1である。$w_\ell$ は先頭 $\ell$ 文字、$\sigma_h$ は $\tau_h$ より後に初めて $O$ が出る時刻とする。$2^{-|w|}F_w=g_w\mathbf1_{C_w}$ から
$$
 \begin{split}
 D_h(A,a)&:=sM_A(s,a)=
 \sum_{\ell\ge0}\mathbb E\big[
 e^{-(h+S_\ell)}\mathbf1_{\tau_h>\ell,\ h+S_\ell\ge\ln A} F_{w_\ell}(a)\big],\\
 R_s^E(a)&=\mathbb E F_{w_{\tau_h}}(a),\qquad
 R_s^O(a)=\mathbb E F_{w_{\sigma_h}}(a).
 \end{split} \tag{3}
$$
よって両前線の積分は正確に1。$D_h(A)$ の積分を $b_h(A)$ と置く。

正の平均の歩行 $-S_\ell$ について
$$
 \sup_u\sum_{\ell\ge0}\Pr(u\le -S_\ell\le u+1)<\infty,\qquad
 \sum_{\ell\ge0}\mathbb E f(h+S_\ell)\longrightarrow d^{-1}\int f \tag{4}
$$
が有界台、区分的連続、有限個の切れ目の $f$ に成立する。[M469 (8)](../merger-loss-20261230/CAP_JA.md) の二項分布の証明で、格子の平行移動を $\ell\ln2$、$O$ の確率を $1/2$、平均を $d$、標準偏差を $(\ln3)/2$ とすればよい。すなわち、再訪の確率は初回から $j$ 手後なら $\Pr(-S_j\le1)\ll\lambda^j$、$\lambda=(1+\sqrt3)/(2\sqrt2)<1$ である。中央の $|\ell-h/d|\le B\sqrt h$ では Stirling 公式で格子点質量を正規密度の格子幅倍に置換し、長さ $\lfloor h^{1/4}\rfloor$ の各組で $\ln2/\ln3$ の無理回転の平均を使う。外側は二項のガウス尾付き点確率により $B\to\infty$ で消える。第一式を単位区間ごとに用いれば第二式は $f(v)=e^{-v}\mathbf1_{v\ge t}$、$t\ge0$ にも成立する。特に $b_h(A)\ll1$。

長さ $\ell\ge k$ で生存条件を $i=\ell-k,\ldots,\ell$ だけに緩める。落とした位置 $i=\ell-j,\ j>k$ で違反し、終点 $v=h+S_\ell\ge0$ なら、最後の $j$ 手の和 $U=S_\ell-S_{\ell-j}>v\ge0$。この $j$ 手を固定し、それ以前の長さについて (4) 第一式で $e^{-v}\mathbf1_{v\ge0}$ を合計すれば一様に $O(1)$。よって総誤差は
$$
 \ll\sum_{j>k}\Pr(S_j>0)\ll\lambda^k.
$$
$k$ 固定で長さ $\ell<k$ は $h\to\infty$ で無視できる。末尾 $k$ 手を固定し、逆順での各部分和と0の最大を $L_k$ とすると、残した条件は $v\ge\max(\ln A,L_k)$。先行部に (4) を適用し、$k\to\infty$ とすれば
$$
 b_h(A)\longrightarrow d^{-1}\mathbb E\min(A^{-1},H^{-1})=c_A. \tag{5}
$$
$A^{-1}\in[0,1]$ 上で左辺は単調かつ極限は連続。$A^{-1}=0$ では双方0とする。有限分割で挟めば収束は $A$ に一様である。

## M480.3　全桁から少数桁までの誤差

$P_b$ を下 $b$ 桁 modulo $3^b$ での条件付き平均とする。大きな整数 $m$ と $m\le h\le m+1$ に対し
$$
 J=\lfloor\sqrt m\rfloor,\qquad b=\lfloor J/4\rfloor .
$$
$T$ は (3) のいずれかとする。以下の一様評価を示す。
$$
 \left\|\sup_{m\le h\le m+1,\ A\ge1}|T-P_b T|\right\|_1\ll_N m^{-N} \quad(N>0). \tag{6}
$$
前線では $A$ は不要。まず語長を切る。$D$ では $\ell$ を数え、前線では $\ell=\tau_h$ を数える。$R^O$ の末尾の $E^rO$ は長さ制限を受けない。$cm\le\ell\le Cm$ だけ残せる。実際 $c\ln2<1/2$ ならこれより短い語は $D$ では重み $\le e^{-m/2}$、前線では不可能。長すぎる場合はいずれも $S_\ell\ge-m-1-\ln2$ を要する。確率 $\le e^{(m+1+\ln2)/2}\lambda^\ell$ の和は $C$ を十分大きくすれば指数的に小さい。条件を緩めたこれらの上界は $h,A$ に共通で、対応する非負の密度の積分にも同じ上界が成立する。$R^O$ で後続の重みを足せば $\sum_{r\ge0}2^{-(r+1)}=1$ である。

残る長さで、生存条件を末尾 $J$ 手に限る。$D$ では $\ell-J\le i\le\ell$ に限り、前線では $\ell-J\le i<\ell$ まで生存し $-\ln2\le h+S_\ell<0$ とする。誤採用には $j>J$ に対し $S_\ell-S_{\ell-j}>-\ln2$ が必要である。従って長さごとに $O(\sum_{j>J}\lambda^j)$ の共通誤差で済む。さらに先頭 $k=\ell-J$ 文字にある $O$ の個数 $n$ が $k/4$ 未満のものは二項尾で落とす。いずれの誤差も積分すれば高々 $O(m e^{-c'J})$。これらの非負の共通上界は $P_b$ を掛けても積分が変わらない。

残した語を先頭 $k$ 文字、末尾 $J$ 文字 $v$ に分け、$R^O$ の場合だけ $v$ にさらに $E^rO$ を付けて $v'$ と呼ぶ。他は $v'=v$。$\ell,n,v$ を固定すれば、緩めた条件と重みは全て決まり、$h,A$ で動いても $[0,1]$ の値しか取らない。先頭 $k$ 文字の $n$ 個目の $O$ は時刻 $t\le k$、その後の $k-t$ 文字は全て $E$。従って $v'$ の確率を除いた密度は、$q=n+\#O(v')$ として
$$
 \sum_{t\le k} 2^{-(k-t)}
 \rho_{n,q}(a-\Delta,t),\quad
 \Delta=3^n2^{-k} B_{\#O(v')}(v'),\quad
 \rho_{n,q}(a,t)=3^q\Pr(B_n\equiv a\bmod3^q,D_n=t). \tag{7}
$$
$n\ge k/4\gg m$、$q\le n+J+1$ なので、任意の固定 $L>0$ について $m$ が十分大きければ $b\le q\le(1+\delta_L)n$ である。[M233 (1)](../ordinary-traces-20261230/JOINT_JA.md) より (7) とその $P_b$ 平均の $L^1$ 距離は $\ll_L b^{-L}$。平行移動は $P_b$ と可換で積分を変えず、$2^{-(k-t)}\le1$ である。$v'$ の確率を足せば1、$\ell,n$ の組は $O(m^2)$ 通り。各組の差の絶対値を足してから上限を押さえられる。よって $L>2N+4$ とすれば (6)。ここでは一つの総手数の確率や一つの三進類の質量で誤差を割っていない。

## M480.4　先頭の短い部分での分解

初めの $J$ 手では必ず生存し、以後の初期高さは $h+S_J\ge m-J\ln2$。その $J$ 手で $O$ が $b$ 個以上なら、どの後続語でも $P_b F_w$ は
$$
 Y_b(a)=3^b\mathbf1_{\{Z\equiv a\bmod3^b\}}
$$
に一致し、これはその先頭部分で決まっている。従って両前線について $P_bR$ のこの部分は $\mathbb E[Y_b\mathbf1_{q_J\ge b}]$ である。$D_h(A)$ では $\ell\ge J$ のこの部分は
$$
 \mathbb E[Y_b\mathbf1_{q_J\ge b}\ b_{h+S_J}(A)].
$$
$Y_b$ の平均は $\rho_b$。$q_J<b$ の確率は $\ll e^{-c'J}$ で、$Y_b$ の該当部分の平均も $L^1$ でこの大きさである。$T$ 側でこの例外を除く際は M480.3 と同じ語長の打切りの後、各長さで重みを1で押さえれば $h,A$ に共通で $L^1$ 誤差 $O(m e^{-c'J})$。$D$ の $\ell<J$ は短すぎる語に含まれる。

$\epsilon_m=\sup_{u\ge m-J\ln2,\ A\ge1}|b_u(A)-c_A|\to0$ と置く。(6) と $\rho_b\to\rho$ の速度を合わせ、$h\in[m,m+1]$ の全てと全ての $A\ge1$ について同時に
$$
 |D_h(A,a)-c_A\rho(a)|\le\epsilon_m\rho(a)+U_m(a),\qquad
 |R_s^E(a)-\rho(a)|+|R_s^O(a)-\rho(a)|\le U_m(a),\qquad
 \|U_m\|_1\ll_N m^{-N}. \tag{8}
$$
$U_m\ge0$ は上で各項ごとに作った共通上界の和で取れる。従って連続パラメータの上限の可測性に頼らず、$\sum_m U_m<\infty$ が $\pi$ ほとんど至る所で成立する。$A$ の上限は $A=1$ と有理数から下から近づければよい。これで (1) のほとんど至る所での収束と $L^1$、さらに (2) が出る。

## M480.5　積分次数の拡張

$C_{uE^rO}\subseteq C_u$ と $\sum_{r\ge0}g_{uE^rO}=3g_u$ より $R_s^O\le3R_s^E$。退出語の最後の $E$ を落とすと合法類を変えずに相異なる生存語になるから $R_s^E\le s M(s,\cdot)$。また $M(s,\cdot)\le X_s$ で、$X_s$ は終値 $g_w\ge s$ だけを課した [M187 末尾](../inverse-tails-20261230/COUNT_JA.md) の全合法語数。同所の一根評価（入力 (W) は M230）から $\pi(sX_s>K)\ll K^{-2}$ が全 $s$ で成立する。極限にも弱 $L^2$ の上界が移る。従って (1) 左辺はそれぞれ一様な弱 $L^2$ 上界を持ち、$L^1$ 収束と組み合わせれば $1\le p<2$ での結論を得る。

## What this result does not prove

普通整数の根は可算集合であり $\pi$ 零集合である。本稿単独では指定された普通整数に (1) を代入できない。[次稿](POINT_JA.md) では別の点ごとの議論を加える。実際 $a=1$ は $OE$ でなく $EO$ を一巡して元に戻るが、位置は巡るごとに $4/3$ 倍となる。三進での合法性が実数の高さ条件を自動的に保証するわけでもない。全ての三進根での収束、非自明周期の排除、非周期逃走の排除は示していない。
