# M233　奇数手数を超えた三進桁と、総手数を残す初等評価

2026-12-30。OPEN、独立監査前。proves_collatz=false。[M229](../visitor-moments-20261230/MIXING_JA.md) の一桁の畳み込みを用いる。目標となる正の割合の余分な桁での混合は [Weaver–Wren, rStation 48 v2](https://rstation.ai/problems/collatz/papers/48) に先行する議論がある。本稿は Fourier 評価や外部の混合定理を前提にしない。用いるエントロピーは自然対数。

$G_i$ は独立で $\Pr(G_i=e)=2^{-e}$、$e=1,2,\ldots$ とする。
$$
 S_n=\sum_{i=1}^nG_i,\qquad
 B_n=\sum_{i=1}^n 3^{i-1}2^{-S_i},\qquad
 \rho_{n,l}(y,t)=3^l\Pr(B_n\equiv y\bmod 3^l,\ S_n=t).
$$
$y$ は三進一様確率 $\pi$ で積分する。有限桁の一様平均だけでもよい。先頭 $n$ 個のギャップで打ち切った $B_n$ を任意桁まで観測し、$l>n$ でも後続を付けない。

任意の $A>0$ に対して $\delta_A>0,C_A<\infty$ があり、$1\le l\le m\le(1+\delta_A)n$ なら
$$
 \boxed{\sum_t\int|\rho_{n,m}(y,t)-\rho_{n,l}(y,t)|\,d\pi(y)
 \le C_A l^{-A}.} \tag{1}
$$
特に $A=12$ では $\delta_A=5^{-26}$ とできる。$m\le n$ に限れば右辺は $C\exp(-c(\ln(l+2))^2)$ でよい。ここでの和は各総手数を別々に比較してから足している。

## 一桁を二つの区間から評価する

法3の分布 $p$ に $k(p)=(3\sum_i p_i^2-1)/2$ を使う。[M229](../visitor-moments-20261230/MIXING_JA.md) の通り、凸、置換不変、$0\le k\le1$、$k(p*q)=k(p)k(q)$、$k(p)\le3(\ln3-H(p))$。$K_{n,l}$ は $S_n$ と $B_n$ の下 $l$ 桁で条件付けた次の一桁の分布に $k$ を施した平均（$n\ge1,l\ge0$）。$K_{0,l}=1$ と置く。
$$
 \sum_t\int|\rho_{n,l+1}-\rho_{n,l}|\,d\pi\le\sqrt{2 K_{n,l}} . \tag{2}
$$
実際、左辺はその条件付き分布から一様分布を引いた絶対値和の平均である。

必要な単調性は二方向ある。
$$
 K_{n+1,l}\le K_{n,l},\qquad
 K_{n,l}\le K_{r,l}K_{n-r,l-r}\quad(1\le r\le\min(n,l)). \tag{3}
$$
前者は $S_n,G_{n+1}$ を追加で開示する。$B_{n+1}-B_n=3^n2^{-S_{n+1}}$ は既知なので、下位桁の開示は $B_n$ の下位桁の開示と同値で、次の桁は平行移動。後者は独立な後半 $B'_{n-r}$ により
$$
 B_n=B_r+3^r2^{-S_r}B'_{n-r}.
$$
$S_r,S'_{n-r}$ と両項の下位桁（$B_r$ の $l$ 桁、$B'_{n-r}$ の $l-r$ 桁）を開示すると $S_n$ と $B_n$ の下位 $l$ 桁が分かる。両部分の次の一桁は条件付きで独立で、和には既知の繰り上がりと単元倍しか加わらない。両部分の履歴も互いに独立なので、$k$ の積の平均は平均の積。両不等式で開示を増やす向きは凸性による。後者の $r=1$ から $K_{n,l}\le K_{n-1,l-1}$ も得る。$l$ だけを動かす単調性は仮定しない。

## 総手数に合わせて桁数を選ぶ

$\gamma=2\ln 2/\ln 3$。任意の固定 $1<\beta<\gamma$ に対し
$$
 \sum_{0\le i\le\beta r}K_{r,i}\ll_\beta\ln(2+r). \tag{4}
$$
$S_r$ を固定して $B_r$ の下 $M=\lfloor S_r/\log_2 3\rfloor$ 桁を見る。$C_r=2^{S_r}B_r$ は正整数で、$C_1=1$、$C_r-3^{r-1}=2^{G_r}C_{r-1}$ かつ $C_{r-1}$ が奇数なので、$C_r,S_r$ は全語を決定する。従って観測した剰余に加えて $N=\lfloor C_r/3^M\rfloor$ を知ればよい。$N\le3 B_r$、$\mathbb E B_r=r/3$（$\mathbb E 2^{-G_i}=1/3$）なので、$H(N),H(S_r)\ll\ln(2+r)$。例えば非負整数値 $U$ に対して $(1+u)^{-2}$ の正規化と比較し $H(U)\le O(1)+2\ln(1+\mathbb E U)$ を使う。

$S_r=t$ での各桁の $k$ の平均を $K_{r,i}(t)$ とする。エントロピー連鎖則と $k$ の上界から
$$
 \mathbb E\sum_{0\le i<M}K_{r,i}(S_r)
 \le3\{\mathbb E M\,\ln3-H(B_r\bmod3^M\mid S_r)\}
 \le 3\{H(S_r)+H(N)\}.
$$
最後は全語のエントロピー $2r\ln2$ と $\mathbb E M\ln3\le2r\ln2$ を使った。$M\le\beta r$ の確率は $O_\beta(1/r)$ である。実際、$\mathbb E S_r=2r,\ \operatorname{Var}S_r=2r$ より Chebyshev の不等式で十分。失う桁数は $O_\beta(r)$ 以下なので (4) を得る。

## 余分の桁に対する反復

$\beta_0<\gamma$ を1より大きく固定する。$1\le l\le\beta_0 n$ なら
$$
 K_{n,l}\ll_{\beta_0} \frac{\ln(l+2)}{l}. \tag{5}
$$
実際 $\beta_0<\beta<\gamma$ とし $r=\lceil l/\beta\rceil$ と置く。$0\le i\le\min(l,n-r)$ について (3) から $K_{n,l}\le K_{n-i,l-i}\le K_{r,l-i}$。十分大きな $l$ でこの $i$ は $\gg_{\beta_0,\beta}l$ 個あり、右辺の和は (4) で抑えられる。

$\beta_0=5/4<\gamma$（$3^5<2^8$）を使う。$l_0=l,n_0=n$ とし
$$
 r_i=\lceil4l_i/5\rceil,\quad
 l_{i+1}=l_i-r_i=\lfloor l_i/5\rfloor,\quad n_{i+1}=n_i-r_i .
$$
$J$ を固定し $1\le l\le(1+5^{-J})n$ とする。$l$ は十分大きいとする。$l-n\le l/(5^J+1)$ の左辺は整数だから
$n_J=\lfloor l/5^J\rfloor-(l-n)\ge0$ である。$J$ 回の (3) と (5) により
$$
 K_{n,l}\le\prod_{i=0}^{J-1}K_{r_i,l_i}
 \ll_J(\ln(l+2)/l)^J . \tag{6}
$$
$D(p\Vert u)\le3\sum_i p_i^2-1=2k(p)$（$u$ は一様、$\ln z\le z-1$ による）。総手数と下 $l$ 桁を保ち、後の $m-l$ 桁だけを独立な一様分布に替えた法に対する元の法の相対エントロピーは、連鎖則から $2\sum_{i=l}^{m-1}K_{n,i}$ 以下。従って (1) の左辺は Pinsker の不等式で $2\sqrt{\sum_{i=l}^{m-1}K_{n,i}}$ 以下である。(6) から $J>2A+1$ を取れば (1)。$A=12$ のとき $J=26$、$A<1/2$ なら $J=2$ でもよい。

$m\le n$ の場合は $J=\lfloor(\ln l)/(2\ln5)\rfloor$ とし、各因子に (5) の同じ定数を使う。$l_i\ge\sqrt l-1$ なので (6) の積は $C\exp(-c(\ln l)^2)$ 以下、(2) を足しても定数を変えれば同じ形である。

## What this result does not prove

$\delta_A$ を $A$ に依存せず正に固定して全ての冪に対する減衰は示していない。合計誤差を一剰余あたりにそのまま割ることもできない。各単元での下界を得るには別に移送の手順が必要である。
