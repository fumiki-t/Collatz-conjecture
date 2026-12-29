# M191–M192　一時刻での小さい始点の個数

2026-12-30。OPEN、独立監査前。proves_collatz=false。初等的な別証明であり、M183–M190 の確率評価は使わない。問題設定は [Weaver, 207 v1, §1](https://rstation.ai/problems/collatz/papers/207)、オフセットの大きさは [M140](../counted-peers-20261229/FIXED_JA.md) を参照。

$\alpha=\log_2 3,\ p=1/\alpha$。$2^{-\beta}+3^{-\beta}=1$ を満たす正数を $\beta$ とする。左辺が連続で狭義減少だから一意。
$$
 \beta=0.7878849\ldots,\qquad \kappa=(1-p)\beta=0.2907848\ldots
$$
近似値は判定には使わない。

## M191　アフィン定数項に届く整数の数

$u$ の短縮写像の最初の $t$ 手で、奇数 $q$ 回、偶数 $z=t-q$ 回とする。
$$
 D_t(u)=2^t3^{-q}T^t u-u
 =\frac13\sum_{0\le i<t,\ T^iu\ {\rm odd}}2^i3^{-q_i(u)}
 \le 2^z(1-(2/3)^q)<2^z .
$$
最後の上界は全ての偶数を先に置く場合。任意の実数 $P$、整数 $r\ge0$ に対し
$$
 \boxed{\#\{u\in\mathbb Z_{>0}:0<P-u\le D_t(u)
        \text{ となる偶数手数 }z\le r\text{ の }t\text{ が存在}\}
 \ \ll 2^{\beta r}.} \tag{14}
$$
$t$ も奇数手数も全て許す。$P-u<1$ は高々一つ。残りは $2^h\le P-u<2^{h+1}$ に分けると $h<r$ かつ $h<t$。先頭 $h$ 手の奇数回数を $a$ とする。先頭部分の $D_h$ は $(2^h-1)/3$ 以下。残りには偶数が高々 $r-h+a$ 回なので
$$
 2^h\le D_t=D_h+2^h3^{-a}D_{t-h}(T^hu)
 <2^h/3+2^r(2/3)^a.
$$
従って先頭語には
$$
 h+(\alpha-1)a < r+\log_2(3/2)
$$
が必要。固定した $h$ の半開区間の幅は $2^h$ で、同じ先頭語の整数は高々一つ。偶数文字の費用を1、奇数文字の費用を $\alpha$ とすれば、あとは費用が右辺以下の全語の個数だけを数えればよい。

各文字に確率 $2^{-\beta},3^{-\beta}$ を与える。費用が $(L-1,L]$ にある語同士は真の接頭辞にならないので個数は高々 $2^{\beta L}$。単位幅の帯を下に足して (14)。特に暗黙定数を避けるには
$$
 1+\sum_{\substack{h\ge0,\ 0\le a\le h\\2^{h+1}3^a<3\cdot2^{r+a}}}\binom ha
$$
を上界にできる。これは整数だけで計算可能。$h\ge r$ は最初に除いてもよい。

## M192　同じ初期値のコピーで、許す遅れを長くする

任意の正整数 $b$、時刻 $m\ge1$、余裕 $H\ge0$ を取る。$k=q_m(b),\ y=T^m b,\ A=2^my/3^k,\ a=\lceil\log_2 A\rceil$。コピー $x=b+2^m$ は $T^mx=y+3^k$ に至る。$V$ を $x$ より小さくこの終点へ $m+H$ 手以内に到達する相異なる正整数の数とする。$J=1$ を $y$ が非周期点のとき、$J=m+1$ を一般の場合の安全な値とする。$b\le2^{m-1}$、
$$
 m\ge a+H-\lfloor pH\rfloor+2
$$
なら
$$
 \boxed{V\ll A[J+(1+a+H)^2] + A^\beta 2^{\kappa H}.} \tag{15}
$$
特に $b$ の非反復を仮定すると $A$ は [M181](FIXED_JA.md) で有界なので、任意の固定 $0<\xi<1/(1-p)$ に対し十分大きい $m$ の全 $0\le H\le\xi m$ で $V\ll_b2^{\kappa H}$。初期値が最終周期でも (15) 自体は範囲内で使える。

**奇数 $k$ 回以内。** 逆語は元の $y$ にも合法で、その源 $s$ とコピーでの源 $u$ は $u=s+\lambda2^m$。長さ $l$、奇数 $j$ 回なら $\lambda=2^{l-m}3^{k-j}$。従って $\lambda<2$、$s\le A\lambda<2A$、$l\le m$。$y$ が非周期点なら各 $s$ につき一つ、一般にも各 $s,l$ につき一つで $2AJ$ 以下。

**奇数 $k$ 回を超える場合。** 逆に $k$ 回目の奇数直後で切る（$k=0$ は空）。切断まで $m+d$ 手、元の根での切断点 $s\le A2^d$、コピーでは $s+2^{m+d}$。特に $d\ge-a$。残りが長さ $t$、奇数 $q\ge1$ 回なら、全体の遅れ $e=d+t\le H$ として
$$
 \lambda=2^e3^{-q},\qquad
 u=\lambda2^m+2^t3^{-q}s-D_t(u),\qquad 0<2^t3^{-q}s\le A\lambda .
$$
$\lambda\ge2$ とすると
$$
 D_t<2^{t-q}=2^{-d}2^{(1-p)e}\lambda^p
 \le 2^{a+(1-p)H}\lambda^p\le 2^{m-2}\lambda.
$$
従って $u>(3/4)2^m\lambda\ge x$ で矛盾。以後 $\lambda<2$。

$(e,q)$ を固定すると $P=\lambda2^m$ は共通。$u\ge P$ は $2A+1$ 個以下。$u<P$ は $P-u\le D_t(u)$、偶数回数は $t-q\le r=e+a-q$。ここで **切断点や切断時刻が異なっても一度だけ** (14) を適用する。よって
$$
 V\le 2AJ+\sum_{\substack{-a\le e\le H,\ 1\le q\le e+a\\2^e<2\cdot3^q}}
 \left(2A+2+
 \sum_{\substack{0\le h<e+a-q,\ 0\le i\le h\\
 2^{h+1}3^i<3\cdot 2^{e+a-q+i}}}\binom hi\right). \tag{16}
$$
この有限式では $pH$ の床も $3^j\le2^H$ となる最大 $j$ として判定できる。$q>p(e-1)$ なので $\sum_q 2^{\beta(e+a-q)}\ll2^{\beta a+\kappa e}$。さらに $e$ で等比和を取り (15) を得る。

## What this result does not prove

(16) を超えたなら仮定のどこかが破れる。$J=1$ の超過は他の条件を確認すれば周期性を保証するが、周期の種類は保証しない。全開始値でこのような超過が起こることも、(15) の指数の最適性も未証明である。
