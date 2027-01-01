# M765–769　実際の高さから短周期語の切替数を測る

2027-01-01。一般証明案、独立監査前。M5 に依存する CONDITIONAL。proves_collatz=false。

偶数では半減、奇数では $(3x+1)/2$ の写像を $T$ とする。$x_s=T^s x$、$x$ は正整数。対数は $\log=\log_2$、$\alpha=\log 3$、$h_s=\log(x_s+1)$、$Q_s$ は最初の $s$ 手での奇数入力数とする。$n$ 手の入力列で $x_0,\ldots,x_{n-1}$ は相異なると仮定する。$x_n$ に条件を課さない。

[M737–740](../height-variation-20270101/SWITCH_JA.md) と同様、入力の偶奇列から長さ $0$ 以上 $d$ 以下の互いに重ならない $K$ 区間を順に除くと、残る $K+1$ 片は各々周期 $b$ 以下とする。空区間は切れ目であり、各片の位相・比率は自由。$P=\max(b,d)$、$b,d\ge1$ は整数。除いた正の長さの区間もそれ自体を周期語の一周期とすれば、元の列は周期 $P$ 以下の高々 $2K+1$ 片になる。端数を許す。

## M765　入口が低い一窓

長さ $t$ の区間で端点を含む全 $t+1$ 点が相異なり、$P=o(t)$ とする。周期 $P$ 以下の有界個の片で覆えるなら、入口を $z$ として

$$
               \liminf\frac{\log(z+1)}t\ge1 .                           \tag{1}
$$

ここでは重なりのない分割を使う。M765 は [L14201](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index.md) の特例でもある。一窓版には [L15821](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15821_cost_of_periodic_pieces/_index.md) と重なる部分がある。以下は [M5](../mixed-budget-20261216/DICTIONARY_JA.md) からの導出であり、その部分空間定理への依存を引き継ぐ。

**証明案。** ある固定 $\delta>0$ について $\log(z+1)\le(1-\delta)t$ となる列に制限し、片の数と各片の長さを $t$ で割った値の極限を固定する。極限が正の片を長い片と呼び、その極限の最小値を $\eta>0$ とする。他の片の長さの総和は $o(t)$。$0<\epsilon<\min(\eta/8,\delta/2)$ を固定する。

長い片の入口では M737 (S4) により高さは $\eta t/2-\alpha P$ 以上である。最後の $\lfloor\epsilon t\rfloor$ 手を除いた区間の全頂点では高さが $\epsilon t/3$ 以上であることを示す。長い片の内部で末尾まで $\epsilon t/2$ 手以上あれば、その接尾語に同じ (S4) を使う。それ以外は次の長い片の入口まで高々 $\epsilon t/2+o(t)$ 手である。最後の長い片にそのような位置が残ることはない。各手で高さは高々 1 しか増えないので、次の入口と比較すれば十分である。

残した長さ $t'=t-\lfloor\epsilon t\rfloor$ の区間に M5 を適用する。尺度は $t'$ とする。各片を完全な周期の反復と長さ $P$ 以下の端数に分ければ、端数の長さの総和は $o(t)$。端数語 $W$ の M5 での費用は $\alpha |W|$ 以下で、高さ下限は上で確認した。従って $t'\le\log z+o(t)$ であり矛盾する。特に $\log(z+1)\le t/2$ の窓では内部の切れ目数は一様に無限大に向かう。一様性がなければ反する窓の列を取れる。

## M766　高さに応じた窓の分割

$R_s\ge h_s$、$R_{s+1}\le R_s+1$ を満たす任意の実数列を使う。特に実際の高さ $R_s=h_s$、または下限で切った $R_s=\max(h_s,B)$ が使える。下がる速さに仮定を置かない。

$$
    W=\sum_{s=0}^{n-1}\frac1{R_s},\qquad
    W_* = W+32\ln(R_{n-1}/R_0),\qquad r=\min_{s<n}R_s.
$$

$W_*\to\infty$、$r/P\to\infty$ なら

$$
                         \boxed{K/W_*\to\infty.}                         \tag{2}
$$

$R_{n-1}\ge R_0$ なら $W_*$ を $W$ に替えた結論を使える。逆に $x=2^{n+\lceil\sqrt n\rceil}$ の $n$ 手は全て偶数で、実際の高さを使えば $r\ge\sqrt n$、$W\asymp\log n$、$P=1$ で $K=0$。大きな初期値からの下降を扱うには入口に関する項が必要になる。

**証明案。** 後ろから

$$
   m_s=\min_{s\le u<n}\left(R_u+\frac{u-s}{32}\right)
$$

を作り、$m_s=R_s$ の時刻を入口候補とし、その集合を $\mathcal G$ とする。候補でない時刻では $m_{s+1}=m_s-1/32$ なので

$$
    1/R_s\le 1/m_s\le32\ln(m_s/m_{s+1}).
$$

候補では $s<n-1$ なら $m_{s+1}\le R_{s+1}\le R_s+1$ より $\ln(m_{s+1}/m_s)\le1/R_s$。$n-1$ は必ず候補なので、差を足し $m_0\le R_0$、$m_{n-1}=R_{n-1}$ を使うと

$$
                 W_*\le33\sum_{s\in\mathcal G}1/R_s .
$$

未処理の最初の候補 $s$ から、その都度 $2R_s\le t<16R_s$ となるただ一つの $t=8^j$ を選ぶ。$s+t\le n-1$ なら $[s,s+t)$ を一窓として採用し、次は $s+t$ 以降の最初の候補を使う。そうでなければ末尾の $n-s\le t$ 項を残して終わる。

一窓内の時刻 $i$ および末尾で、それぞれの入口を $s$ として、候補の定義から

$$
        t/32<R_s/2<R_s-(i-s)/32\le R_i\le R_s+t\le 2t .
$$

従って一窓または末尾から候補の重みの和への寄与は高々 32。全候補を処理したので、採用窓は少なくとも $W_*/(33\cdot32)-1$ 個あり、各々が M765 の条件を満たす。各窓の内部の切れ目は重ならず、全体で高々 $2K$ 個。これで (2) を得る。ここまで累積奇数比率の仮定はない。

**固定初期整数の場合。** 非反復軌道で $W_h=\sum_{s<n}1/h_s$ と置くと $h_s\le h_0+s$ より $W_h\to\infty$。$P=o(\log W_h)$ なら

$$
                          K/W_h\to\infty .
$$

実際 $R_s=\max(h_s,(\log W_h)/2)$ と置く。相異性から切り上げた時刻は高々 $\sqrt{W_h}$ 個で、それぞれの重みの損失は高々1。十分大きい $n$ で $R_0=r$ なので、(2) が直接使える。特に $P$ を固定すれば、成長の遅い時刻ほど重く数えられる。

## M767　尺度の分散を使う定量版（外部補題に条件付き）

$$
   M=\max_{j\ge0}\sum_{\substack{0\le i<n\\8^j/32<R_i\le2\cdot8^j}}
                     \frac1{R_i},\qquad
   L=\min\left(\frac {W_*}M,\log\frac rP\right).
$$

$W_*,L\to\infty$ とする。この節だけは外部の公開研究稿 [L16198 §5, Scale theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof.md) を仮定する。その場合

$$
                   \boxed{K\gg W_*(L/\log L)^{1/8}.}                      \tag{3}
$$

同稿の (8) は異なる周期語を許して一尺度で一窓ずつ数える。ここでは各尺度で窓数を制限せず、例外尺度が失わせる重みを $M$ で抑える。同稿の外部補題の独立検証や優先性の確定は行っていない。

**条件付きの導出。** $u=\lfloor (L/\log L)^{1/8}/128\rfloor$ とする。十分大きな $L$ で $u\ge2$。外部補題で

$$
  B=(32u)^8,\qquad A_0=64 B\lceil\log B\rceil,\qquad G=16\lceil\log B\rceil
$$

と置くと、$t=8^j$、$\log t\ge A_0$ のうち、入口 $v\le2^{t/2}$ で全頂点相異なる長さ $t$ の軌道に、周期 $t/2^{64u}$ 以下の $u$ 片以内への分割が存在する尺度は高々 $B(G+1)$ 個である。$B\le L/(2^{16}\log L)$、$\lceil\log B\rceil\le\log L$ より $A_0\le L/512$、$B(G+1)\le L/1024$。また $64u\le L$。

M766 の全採用窓で $\log(t/P)\ge L$。例外尺度に属する採用窓を全部外しても、失う重みは M766 の $R_i$ の範囲から高々 $ML/1024\le W_*/1024$。候補の重みはもともと $W_*/33$ 以上なので、末尾を除き残る候補の重みは $\gg W_*$、残る窓の数も $\gg W_*$。各窓の内部に少なくとも $u$ 個の切れ目が必要なので (3) を得る。

## M768　片側の奇数個数条件と臨界域

$0\le\mu\le1$、$A\ge0$ に対し、M737 (S1) の上側だけを仮定する。

$$
           Q_s-\mu s\le A+(b+d)(K+1)\qquad(0\le s\le n).
$$
$$
   \gamma=\alpha\mu-1,\qquad g=\max(0,\gamma),\qquad
   D=1+b+d+A+\log(x+1),\qquad H=\log(n/D)\to\infty .
$$

このとき次を得る。

* $g=O(\sqrt{D/n})$ なら $\displaystyle K/\sqrt{n/D}\to\infty$。
* $g>0$、$E=\log(ng^2/D)\to\infty$ なら
  $$
                  \boxed{\displaystyle gK/E\to\infty.}                  \tag{4}
  $$
  さらに M767 と同じ外部補題を仮定すれば
  $$
                     gK\gg E(E/\log E)^{1/8}.                            \tag{5}
  $$

**証明案。** 入力の相異性から $\sum_{s<n}1/x_s\le 1+\ln n$ であり、各奇数手での対数増分は $\alpha-1+\log(1+1/(3x_s))$。直接足せば

$$
 h_s\le 1+\log x+\alpha Q_s-s+\frac{1+\ln n}{3\ln 2}
          \le gs+O(D(K+1)+\log n).                                      \tag{6}
$$

初めの場合に結論が偽なら $K=O(\sqrt{n/D})$ の部分列を取る。すると $R_s=C\sqrt{nD}$ と定数で置ける。$C$ はその列に応じた十分大きな定数である。$r/P\gg\sqrt{n/D}$、$W\asymp\sqrt{n/D}$ なので M766 に矛盾する。

次の場合は $K\le E^2/g$ の項を調べれば十分である。$H=E+2\log(1/g)$ と $\log n=\log D+H$ より、十分大きい絶対定数 $C$ を取れば

$$
               R_s=R_0+gs,\qquad R_0=C D E^2/g
$$

が (6) を上から抑える。$r/P\ge CE^2/g\to\infty$、$0<g<1$。単調な関数の積分比較から

$$
   \frac1g\ln(1+ng/R_0)\le W\le
       \frac1{R_0}+\frac1g\ln(1+ng/R_0).
$$

$ng/R_0=2^E/(CE^2)$ なので $W\sim(\ln 2)E/g$。$R_s$ は非減少なので $W_*\ge W$。これを M766 に入れて (4) を得る。

定量版では $R_0$ をさらに大きい $D\,2^{E/2}/g$ に替える。今度は $W\sim(\ln 2)E/(2g)$、$\log(r/P)\ge E/2$。各尺度で $R_s$ が $t/32$ と $2t$ の間にある時刻は一つの区間をなし、同じ積分比較で重みの和は $1/R_0+(\ln64)/g$ 以下。$W_*\ge W$ ゆえに $L\gg E$。M767 の (3) が (5) を与える。

## M769　前稿の二乗対数評価との接続

今度は M737 の **両側** の (S1) を仮定する。$0<\gamma\to0$、$E=\log(n\gamma^2/D)\to\infty$ なら

$$
         \boxed{\displaystyle
          \liminf\frac{\gamma K\log(1/\gamma)}{E^2}\ge\frac{\ln 2}{4}.}  \tag{7}
$$

**証明案。** 左辺の比が有界な任意の部分列で、M768 (4) により $\log(1/\gamma)=o(E)$。従って $H=E+2\log(1/\gamma)\sim E$、M740 (S2) が適用できる。外部補題 L16198 は (7) に不要。

例えば $\gamma=(D/n)^\rho$、固定 $0<\rho<1/2$ の場合は、両側条件を待たず (4) により $K/((n/D)^\rho H)\to\infty$。M740 (S2) はこの領域を直接扱っていない。$\gamma=O(\sqrt{D/n})$ の側でも M737 の定数倍を超える。ただし、$\gamma$ の小さい領域ほど、該当する分割が存在するという仮定自体の強さにも注意を要する。

## What this result does not prove

外部の尺度補題なしに (3)、(5) を示したわけではない。M765 からの定性的部分は部分空間定理に依存し、有効な閾値をここで出していない。$K$ が大きい軌道や、本質的に周期上限が大きい軌道は排除しない。非周期逃走も正の非自明周期も未解決である。
