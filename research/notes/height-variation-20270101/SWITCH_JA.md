# M737–740　異なる短周期語の切替と、臨界密度での切替数

2027-01-01。H72、H133。独立監査前の一般証明案、OPEN。proves_collatz=false。

$T$ は偶数で半減、奇数で $(3x+1)/2$。$x_t=T^t x$、始点 $x$ は正整数。対数は $\log=\log_2$、$\alpha=\log 3$。時刻 $i$ の入力の偶奇を $a_i\in\{0,1\}$、最初の $t$ 入力の奇数個数を $Q_t$ とする。

**結論。** $n$ 手の入力語から、順番に並ぶ $K$ 個の区間を外す。長さは各々 $0$ 以上 $d$ 以下、空区間も切れ目一つと数える。残る $K+1$ 個の片はそれぞれ周期 $1\le p\le b$ の両側無限二進列の一部分とする。$b,d\ge1$ は整数。片ごとに語・周期・位相を替えられる。

最も簡単な場合は、全周期語が一周期あたり同じ奇数比率 $\mu$ を持つ場合である。この場合は $A=0$ とする。より一般には $0\le\mu\le1$ と $A\ge0$ があって
$$
           \max_{0\le t\le n}|Q_t-\mu t|\le A+(b+d)(K+1)                         \tag{S1}
$$
とする。共通比率の場合は一片の端数による誤差が $b$ 以下であり (S1) が従う。異なる比率でも **全体の累積ずれ** が (S1) を満たせばよい。
$$
       \theta=\alpha\mu,\quad \gamma=\theta-1,\quad
       D=1+b+d+A+\log(x+1),\qquad H=\log(n/D).
$$
全パラメータを動かして $H\to\infty$ とする。$x_0,\ldots,x_{n-1}$ は相異なると仮定する。$\gamma$ が正の定数以上のときは相異性も不要。

* **M739**　$\displaystyle\liminf K/H^2\ge 0.04802$。
* **M740**　$\gamma\to0$ なら $K/H^2\to\infty$。特に $\gamma>0$、$\log(1/\gamma)=o(H)$ で $\gamma\to0$ なら
$$
        \boxed{\displaystyle\liminf\frac{K\gamma\log(1/\gamma)}{H^2}
                              \ \ge\ \frac{\ln 2}{4}.}                            \tag{S2}
$$
* **M737**　$\gamma\le0$ なら $K+1\gg\sqrt{n/D}$。また (S1) を課さなくても、各周期語の密度の最大を使う別の評価がある。

例えば一つの固定周期列と比較したハミング不一致点を一つずつ除けば $K$ は不一致数になる。削除や挿入の後で位相を動かす場合も、編集操作ごとに長さ0か1を除けばよい。$b$ が固定でなくてもよく、互いに循環移動でない周期語を切り替えてよい。

**先行稿。** [M89](../horizon-20261229/FAST_JA.md) の一般の異種短周期区間の結果は対数と二重対数の積で、周期間の比率条件を必要としない。奇数列と比較した偶数手数には [L13534](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L13534_squared_log_even_step_floor/_index.md)、[L16071](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16071_even_steps_in_clusters/_proof.md) の二乗対数下界がある。以下の一次・二次多項式と係数 $0.04802$ は [L15467 の covers](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers.md) に従う。同稿は偶数手数でさらに強い係数 $0.04824224714425$ を掲げる。今回の焦点は有理周期参照の切替、比率のずれ、$\gamma\to0$ に伴う利得である。先行稿の定理を前提とせず、必要な適用を以下で導く。文献上の優先性は未確認。

## M737　まず高さと長さを比較する

$0\le s<t\le n$ で $f_t=\alpha Q_t-t$ とすると
$$
       x_t=2^{f_t-f_s} x_s+\tfrac12\sum_{s\le i<t} a_i2^{f_t-f_{i+1}} .
$$
従って (S1) の下で
$$
      \log(x_s+1)\le\gamma_+ s+O(D(K+1)+\log n),\qquad
                   \gamma_+=\max(0,\gamma).                              \tag{S3}
$$
一片が周期 $p$ のとき、位相ごとの有理固定点 $v_i$ は分母 $|2^p-3^u|$ で書ける。$u$ は一周期の1の数で、分母は奇数、分子・分母は絶対値 $3^p$ 以下。実際、周期のアフィン式の定数項分子は全て1のときの $3^p-2^p$ 以下。各位相で $2v_{i+1}=3^{a_i}v_i+a_i$ が成り立つ。長さ $l$ の片の入口 $x_s$ で $x_s\ne v_s$ なら、$2^l$ は入口の差の分子を割り、
$$
                           l\le\log(x_s+1)+\alpha b .                    \tag{S4}
$$
等しい場合は相異性から $l\le p$ であり同じ上界でよい。これを足し、
$$
 n\le (K+1)\left(\gamma_+ n+O(D(K+1)+\log n)\right).                       \tag{S5}
$$
$\gamma\le0$ または $0<\gamma\le H^{-3}$ の場合、$(K+1)\gamma_+\ge1/2$ か、$K+1\gg\sqrt{n/D}$。後者は $(\log n)/D\le H+O(1)=o(\sqrt{n/D})$ から従う。

**比率の条件を外した場合。** (S1) を使わず、周期語の各密度 $\mu_i$ に対し $g=\max_i(0,\alpha\mu_i-1)$ とする。最初の $j$ 片と間・直後の除外区間の長さを合わせた時刻を $s_j$（$s_0=0$）とする。その接尾語では $f_{s_j}-f_t\le g s_j+O(j(b+d))$。よって (S4) から、$D_0=1+b+d+\log(x+1)+\log n$ として
$$
     s_{j+1}\le(1+g)s_j+C D_0(j+1),\qquad
     n\le C D_0\sum_{j=1}^{K+1}j(1+g)^{K+1-j}.                           \tag{S6}
$$
相異性を使うのは (S4) の等号時だけである。

## M738　一区間の有理参照と符号つき多項式

ある窓を時刻0から $N$ 手として、始点を $x$、切れ目・除外区間を $k$ 個と書き直す。$\Delta=\max_{i\le N}|Q_i-\mu i|$、$F=1+\Delta+(b+d)(k+1)$ とする。今回だけの大文字 $Q$ は整数の分割数で、添字つき $Q_i$ とは異なる。$\gamma>0$ とする。

**入口式。** 残した片の各位置では M737 の $v_i$ を使い、外した位置と終端 $N$ では $v_i=0$ とする。共通奇分母 $q$ は高々 $k+1$ 個の周期分母の積でよい。$Y_i=q(x_i-v_i)$ に対し
$$
     2Y_{i+1}=3^{a_i}Y_i+\delta_i,\qquad
     \delta_i=q(3^{a_i}v_i+a_i-2v_{i+1}) .
$$
$\delta_i$ は整数、$\log(1+|\delta_i|)=O(F)$。その台は長さ $d+1$ の区間 $k+1$ 個で覆える。各除外区間の直前一手と終端直前一手を含めたためである。従って
$$
   Y_0+\sum_{i<N}\delta_i2^i3^{-Q_{i+1}}
          =2^N3^{-Q_N}q x_N\ge qx,\qquad
   v_2(2^N3^{-Q_N}q x_N)\ge N.                                           \tag{S7}
$$
右辺の下界は真の軌道の正値性から出る。$\delta_i$ の符号も参照点と始点の不一致も仮定しない。

**共通の目盛り。** $Q\ge8$ を固定し $N/(F Q^{k+1})\to\infty$ と仮定する。各被覆区間の代表位置 $\sigma$ について、ある整数 $m$ で
$$
    \|m\sigma/N\|_{\mathbb R/\mathbb Z}\le1/Q,\qquad
    m\to\infty,\quad h=N/m,\quad F=o(h).
$$
実際 $M=\lfloor\sqrt{N/(FQ^{k+1})}\rfloor$ とし $iM$、$0\le i\le Q^{k+1}$ の代表位置の小数部分ベクトルを辺 $1/Q$ の箱に入れ、同じ箱の二つの正の添字差に $M$ を掛ける。代表を要しない場合は $m=M$ とする。$\delta_i\ne0$ なら対応する代表の目盛り $l_i$ は $0\le l_i\le m$ で
$$
 |i-\lfloor hl_i\rfloor|\le R=\lceil h/Q+d+2\rceil .
$$
$R'=\lceil\mu R+\Delta+3\rceil$、$C_0=2^R3^{R'}$、$W_j=2^{\lfloor hj\rfloor}3^{-\lfloor\mu hj\rfloor}$ と置く。
$$
 Z=C_0 Y_0,\qquad S(X)=\sum_{\delta_i\ne0} C_0\delta_i 2^i3^{-Q_{i+1}}X^{l_i},
 \quad V=Z+S(1).
$$
$V\ge x,\ v_2(V)\ge N$、$|Z|\le(x+1)2^{O(h+F)}$。基底 $W_j X^j$ での $S$ の係数は整数で、絶対値和の対数（和が1未満なら0）は
$$
                    \le B h+O(F),\qquad B=2\theta/Q .                   \tag{S8}
$$
実際 $r_i=i-\lfloor hl_i\rfloor$、$s_i=Q_{i+1}-\lfloor\mu hl_i\rfloor$ は $|r_i|\le R$、$|s_i|\le R'$、$s_i=\mu r_i+O(\Delta+1)$。係数の各項は $\delta_i2^{R+r_i}3^{R'-s_i}$ で、対数は高々 $(1+\theta)R-\gamma r_i+O(F)\le2\theta R+O(F)$。項数は $O(F)$。また
$$
 2W_iW_j/W_{i+j}\in\{1,2,3,6\},\qquad
 \tfrac12\,2^{-\gamma hj}\le W_j\le 3\,2^{-\gamma hj}.                 \tag{S9}
$$

**一次の評価。** $\gamma\to\gamma_0>0$、$\log(x+1)/N\to\lambda<\infty$ とする。以下、固定した余裕を比較する不等式では $\gamma,\theta,B$ の極限を同じ記号で書く。上の仮定 $N/(FQ^{k+1})\to\infty$ から
$$
      \lambda\ge 1-\theta\,\frac{\gamma+B}{2\gamma+B}.                 \tag{S10}
$$
逆なら $(\gamma+B)/(2\gamma+B)<r<(1-\lambda)/\theta$ と取り、$0<u<\gamma$ を十分上端に近づけて $ru>(1-r)(u+B)$ とする。$L=\lfloor rm\rfloor$ とし
$$
           P=2\sum_{j=0}^L c_j W_j X^j,\qquad
           0\le c_j\le\lfloor 2^{uh}\rfloor,\quad c_j\in\mathbb Z.
$$
$PS$ の重みつき係数（基底 $W_jX^j$ での係数）は整数で、絶対値は $2^{(u+B+o(1))h}$ 以下。(S8) の絶対値和と $P$ の最大係数を使うため、$\log m=o(h)$ は不要。よって次数 $L+1,\ldots,m-1$ の係数の並びは高々 $2^{((1-r)(u+B)+o(1))N}$ 通り、選択は $2^{(ru+o(1))N}$ 通り。衝突した二つの差を改めて $P$ とし、$P_0=(PS)_{\le L}$ と置く。下添字の不等式は残す次数を表す。

$P$ の最初の非零係数の次数を $J$ とすると、$u<\gamma$ と (S9) より、後続項の絶対値和は $o(W_J)$。従って $|P(1)|\ge W_J$。$PS-P_0$ は次数 $m$ 以上で、その値は $X=1$ で $o(W_J)$ である。従って
$$
       ZP(1)+P_0(1)=VP(1)-(PS-P_0)(1)
$$
は $V\ge1$ により非零で、右辺の2進付値は $N$ 以上。左辺に $3^{\lfloor\mu hL\rfloor}$ を掛けた整数は絶対値が $2^{(\theta r+\lambda+o(1))N}$ 以下。指数が1未満で矛盾。

**二次の評価。** $Q=30$ とすると
$$
                \lambda\ge\gamma s_*,\qquad s_*=0.29825.             \tag{S11}
$$
実際 (S10) は $\lambda/\gamma\ge(1-\gamma-B)/(2\gamma+B)$ であり、$B=(1+\gamma)/15$。$\gamma\le0.54$ ではこれで十分。残る $0.54<\gamma\le\alpha-1<0.584963$ で (S11) が偽と仮定する。まず
$$
  l=\lambda/\gamma,\quad u=\gamma,\qquad
  t=1+2B/\gamma-(3+3B/\gamma)l,\quad r=t+l
$$
とする。$0.242<l<0.29825$、$0<t<r<1$、$\theta l<\gamma$ であり、
$$
  1+t-\theta r-2\lambda=1-\gamma-2B-(1-3B)l>0,\qquad
  ru+l(u+B)=(1-l)(u+2B).
$$
不等式は右辺に $\gamma=0.584963,\ l=0.29825$ を入れても $0.00000164295>0$。$\alpha$ の上限には $3^{2966}<2^{4701}$ が使える。$r=t+l$ を保ちつつ、$t$ を少し増してから $l,u$ を十分わずかに下げる。これで他の狭義不等式を保ち
$$
   0<u<\gamma,\quad \gamma l<\lambda,\qquad
             ru+l(u+B)>(1-l)(u+2B)                                    \tag{S12}
$$
とできる。

$L=\lfloor rm\rfloor,\ J=\lfloor tm\rfloor$ として
$$
  P_2=4\sum_{j=0}^L c_j W_jX^j,\qquad
  P'=4\sum_{j=J}^L d_j W_jX^j
$$
の整数桁をそれぞれ $0\le c_j\le 2^{uh},\ 0\le d_j\le 2^{(u+B)h}$ から選ぶ。
$$
\begin{aligned}
 P_1&=P'-(2P_2 S)_{<J},&\qquad G_1&=P_1+2P_2 S,\\
 P_0&=-(P_1 S+P_2 S^2)_{\le L},& G_0&=P_0+P_1 S+P_2 S^2 .
\end{aligned}
$$
(S9) の積の損失は2回までなので、初めの係数4により全ての重みつき係数は整数。$P_i,G_i$ ではそれぞれの絶対値は $2^{(u+(2-i)B+o(1))h}$ 以下。(S8) を使えば積のたびに $S$ の絶対値和しか必要ない。$G_0$ の次数 $L+1,\ldots,m+J-1$ の係数列は $2^{((1-l)(u+2B)+o(1))N}$ 通り以下であり、選択の指数は $ru+l(u+B)$ なので (S12) により衝突する。差を取った後も同じ記号とすると、$P_2,P'$ は同時には零でなく、$G_1$ は次数 $J$ 以上、$G_0$ は次数 $m+J$ 以上である。

次の式では全ての多項式を1で評価する。
$$
        P_0-ZP_1+Z^2P_2=G_0-VG_1+V^2P_2 .                            \tag{S13}
$$
右辺の2進付値は $N+\lfloor hJ\rfloor$ 以上、左辺に $3^{\lfloor\mu hL\rfloor}$ を掛けた整数の絶対値は $2^{(\theta r+2\lambda+o(1))N}$ 以下。従って両辺は零。

しかし $V\ge x$ と (S8)、$Z$ の上界から $V=2^{(\lambda+o(1))N}$。$P_2\ne0$ なら一次の場合と同様に初項で下から評価し、$|V^2P_2|\ge2^{(2\lambda-\gamma r+o(1))N}$。他の二項の上界指数 $\lambda-\gamma t,-\gamma(1+t)$ より大きく、矛盾。$P_2=0$ なら $G_1=P'\ne0$。最後の非零桁の絶対値は $3^{\lfloor\mu h\rfloor}$ 未満である（$u+B<\theta$）。従ってその次数までの3冪分母を払っても、それ以前の項とは3進付値が異なり $G_1(1)\ne0$。分母と2進付値から $|G_1(1)|\ge2^{(t-\theta r+o(1))N}$。$\theta l<\gamma$ より $t-\theta r>-\gamma(1+t)$ で、$V\ge1$ を使えばまた矛盾する。これで (S11) が従う。

## M739　同じ比率または累積ずれの小さい多数の片

まず $\gamma\to\gamma_0>0$ とする。$K=O(H^2)$ の部分列だけ調べればよい。定数 $a>1+1/s_*$ を固定し、$s_0=\lceil D H^6\rceil$ から $s_{j+1}=\lceil a s_j\rceil$ とし、$s_{j+1}\le n$ の各窓
$$
                    [s_j,s_{j+1}-d)
$$
を取る。除外区間は交わる窓で切り詰め、空の切れ目は窓の内点にあるものを数える。一つの除外区間は高々一窓で数えられる。窓の長さを $N$、その除外個数を $k$ とすると、(S1) を両端に用いて $\Delta\le2(A+(b+d)(K+1))$、$F=O(DH^2)$。また (S3) から一様に
$$
           \frac{\log(x_{s_j}+1)}{N}\le \frac{\gamma_0}{a-1}+o(1)
                                        <\gamma_0s_* .
$$
従って $N/(F30^{k+1})$ は全窓で有界。さもなければ、無限に向かう窓列を取り、左辺が収束する部分列で (S11) に矛盾する。よって
$$
        k\ \ge\ \frac{\log(s_j/D)-O(\log H)}{\log 30}.
$$
窓の数は $H/\log a+O(\log H)$。実際 $s_0a^j\le s_j\le(s_0+1/(a-1))a^j$ である。$\log(s_j/D)\ge j\log a$ と各窓での下界を足すと
$$
             \liminf K/H^2\ \ge\ \frac1{2\log a\log30}.
$$
$a\downarrow1+1/s_*=5193/1193$ とすれば $0.04802$ より大きい。整数比較 $30^{827}<2^{4058},\ 5193^{951}<2^{2018}1193^{951}$ で検証できる。$\gamma$ の極限が正でない部分列は M737 と次節で扱えばよい。相異性を必要としないのは、この正の極限の場合に (S4) を使わないためである。

## M740　臨界密度に接近する場合

$0<\gamma\to0,\ \log(1/\gamma)=o(H)$ とする。まず M738 で $Q=\lceil\gamma^{-1}\log(1/\gamma)\rceil$ としたとき
$$
      \frac{\gamma N}{F Q^{k+1}}\to\infty
             \quad\Longrightarrow\quad
      \liminf\frac{\log(x+1)}{N}\ge\tfrac12 .                           \tag{S14}
$$
実際 $M=\lfloor\sqrt{\gamma N/(FQ^{k+1})}\rfloor$ に改めれば $m\to\infty,\ F=o(\gamma h),\ \gamma h\to\infty$。$B=o(\gamma)$ なので (S8) の係数和は $2^{o(\gamma h)}$ 以下。左の仮定の下で右辺に反し、対数比が $\lambda<1/2$ に収束する部分列を取る。一次の証明で $1/2<r<1-\lambda$ を固定し、$u=\gamma/2$ とすれば、選択の対数は $(r/2+o(1))\gamma N$、条件の値の数の対数は $((1-r)/2+o(1))\gamma N$ 以下。切り捨ての誤差は $m\to\infty,\ \gamma h\to\infty$ により吸収できる。初項と後続項は $\gamma h\to\infty$ で分離でき、尾部も同様に小さい。分母を払った整数の上界指数は $r+\lambda+o(1)<1$。これで (S14) が従う。

(S2) について $K=O(H^2/(\gamma\log(1/\gamma)))$ の部分列を取る。$c>2$ を固定し、今度は
$$
                 s_0=\lceil D H^6\gamma^{-4}\rceil,\qquad a=1+c\gamma .
$$
$\log(s_0/D)=o(H)$ である。M739 と同じ窓において $N=(c+o(1))\gamma s_j,\ F=O(DH^2/\gamma)$ で、(S3) により $\log(x_{s_j}+1)/N\le1/c+o(1)$。従って (S14) から $\gamma N/(F Q^{k+1})$ は一様有界であり、
$$
        k\ge\frac{\log(s_j/D)-O(\log H+\log(1/\gamma))}{\log Q}.
$$
M739 の $s_j$ の上下界から窓の数は $(1+o(1))H/\log a$、和は
$$
      K\ge(1-o(1))\,\frac{H^2}{2\log a\log Q}.
$$
$\log a\sim c\gamma/\ln 2,\ \log Q\sim\log(1/\gamma)$ を用い $c\downarrow2$ として (S2) を得る。

$\gamma\to0$ で $\gamma\le H^{-3}$ の項は (S5) により $K/H^2\to\infty$、その他の項では $\log(1/\gamma)\le3\log H=o(H)$ なので (S2) で同じ結論となる。これで全ての部分列について M739–740 の主張が従う。

## What this result does not prove

**境界と限界。** 例えば $x=1$ の反復語は周期2であり、負の $\gamma$ の場合の相異性を単に外せない。任意の異種周期で (S1) の左辺が $n$ に比例し $b,d,K$ が小さい場合、$A$ が大きくなり $H\to\infty$ 自体が成り立たない。この場合にも (S6) は使えるが、ここで全ての異種周期に対する二乗対数下界を得たわけではない。切替が多い軌道や、正の未知周期を排除していない。
