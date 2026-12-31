# M693–M696　期限つきの一親集計と、小さい始点からの有限時間の上昇

2027-01-01。一般証明候補、独立数学監査前。H72 は OPEN。proves_collatz=false。

[M682–685](../local-sums-20270101/SPEED_JA.md) の**全員版**に限る。$T(x)$ は偶数で $x/2$、奇数で $(3x+1)/2$。$\log$ は底2、$\ln$ は自然対数とする。$\alpha=\log 3,\ \mu=2-\alpha,\ \beta=2/\mu$。$X=2^m$ で $m$ は正整数、$v$ は $[X,2X)$ の一様整数。初めて $v$ を厳密に超す手数を $t(v)$、その値を $g(v)$ とする。該当しなければ両方 $\infty$。$L\ge1$ は実数とし
$$
 C_m(L)=\max_{X<n\le3X}\Pr(t(v)\le L,\ g(v)=n),\qquad
 A_m(L)=1-\log C_m(L)
$$
と略す。奇数の $v$ は一手で親を持つので $1\le A_m(L)\le m+1$。

## M693　平均より早く指定点に着く始点の一様な下界

十分大きい $h=\log(H/y)$、正整数 $3\nmid y$、$0\le s\le c h$ で、ある絶対定数 $c,C>0$ により
$$
 \#\big\{H/2<x<H:\ 3\nmid x,\ \exists\, t\le\beta h-s,\ T^t x=y,\
              2y\le T^i x<x\ (1\le i<t)\big\}
 \ge \frac H y\,2^{-C(1+s^2/h)} .                                   \tag{T1}
$$
作る経路では $y$ は初めて $[1,2y-1]$ に入る値である。

まず [M579–580](../threshold-20261231/ENTRY_JA.md) の (6) で $3\nmid x$ と $t\le\beta h-2\sqrt h$ を同時に課せることを示す。逆側の奇数回数を $q$ とし、同稿の $v_0=2^D y$ を使う。M579 (5) の合同を
$$
 B_q\equiv v_0+3^q\pmod{3^{q+1}}
$$
に強める。末尾制限を課す前の下界は [M235 (10)](../ordinary-traces-20261230/LOCAL_JA.md) の余分な一桁指定で得られる。末尾違反の上界ではその一桁を外して M579 通りに数える。固定の中央範囲を先に取り、違反の寄与が強めた下界の半分以下になるよう定数 $d$ を大きくすればよい。このとき
$x=2^{d+S_q}3^{-q}(v_0-B_q)$ は単元である。

M580 (7) の奇数回数の範囲を
$$
 h/\mu-3\sqrt h\le q\le h/\mu-2\sqrt h
$$
に変える。位相条件はそのままなので $\gg\sqrt h$ 個の $q$ があり、$S_q=h+\alpha q-D-d+O(1)$ から $|S_q-2q|\le10\sqrt q$ が十分大きい $h$ で成立する。よって上の中央範囲には10を使える。全手数は $t=h+\alpha q+O(1)\le\beta h-2\sqrt h$。M580 の計算では $x$ からの最初の半減の後、途中の値は $H/2$ 以下であり、全て $x$ より小さい。異なる時刻は $[1,2y-1]$ への初到着時刻で区別できる。これで一段当たりの個数下界 $c_1 H/y$ が従う。$0<c_1<1$ とする。

次に $k=\max(1,\lceil s^2/h\rceil)$、$H_i=y2^{ih/k}$、$H_0=y$ とする。$c$ を小さくすると $h/k$ は一段版を使えるだけ大きい。下から上に向け、$u_0=y$ とし $u_{i-1}$ を目標に上端 $H_i$ の一段版で $u_i$ を選ぶ。各段 $u_i\in(H_i/2,H_i)$ は単元。$h_i=\log(H_i/u_{i-1})$ は $[h/k,h/k+1)$ にあるので
$$
 t_{\rm total}\le \beta(h+k)-2\sqrt{kh}.
$$
$h/k\ge\beta^2$ とすれば $t_{\rm total}\le\beta h-\sqrt{kh}\le\beta h-s$。

全ての中間点 $u_{i-1}$ は $u_i$ から見て初めて $H_{i-1}$ 以下となる値である。実際、直前までは $2u_{i-1}>H_{i-1}$。従って最終の $x=u_k$ から全選択を復元できる。各段の個数下界は $c_1H_i/H_{i-1}$ なので、掛けて $c_1^k H/y$ を得る。段間の確率的独立性は使わない。

**区間の変更。** 任意の固定 $1/2<\xi<1$ で $\xi H<x<H$ に狭めても、$c,C$ を $\xi$ に依存させてよいなら (T1) が成立する。最上段の M580 (7) にある $[3/4,7/8]$ を $(\xi,1)$ の固定閉区間 $[a,b]$（$a<b$）に換え、$(1-K_C/(2^D y))a>\xi$ となるよう $D$ を固定する。途中の $v_i$ ($i\ge1$) は $bH/4$ 以下となり、その後の点も $H/2$ 以下。$q$ の回転で使う弧の幅は $\log(b/a)>0$ である。

## M694　上昇に使える時間を有限の最小値に入れる

$w_+=\max(w,0)$ とし
$$
 D_m(L)=\min\left(\{m\}\cup
 \left\{\log(y+1)+\frac{(\beta m+j-L)_+^2}{m}:
       y\in\mathbb Z_{\ge1},\ j\in\mathbb Z_{\ge0},\ T^jy>2^m\right\}\right).
$$
$y<2^m,\ j<L+m$ に限って同じなので有限表で決まる。絶対定数で
$$
 \boxed{ D_m(L)\ll A_m(L)\ll D_{m+1}(L)+\log(1+L). }                     \tag{T2}
$$
二つの $D$ の添字の差は、逆向きに同じ始点帯を全部超すためである。

**人数の上界。** $1\le r\le c_0m$ とし $c_0$ は十分小さい固定定数。$Y=2^{\lceil r\rceil}$、$\tau=\inf\{i:T^i v\le Y\}$ とする。[M424 (7)](../late-targets-20261230/RECORD_JA.md) と同稿の (10)、[M284](../critical-moments-20261230/PATH_JA.md) により、確率 $O(2^{-c_2 r})$ の例外を除いて
$$
 |\tau-\beta m|\le K\sqrt{mr},\qquad
 \max_{i\le\lfloor\beta m\rfloor}|q_i(v)-i/2|\le K\sqrt{mr}.              \tag{T3}
$$
$q_i$ は奇数入力数。M424 (10) で必要な $C_*\log Y\le K\sqrt{mr}\le m$ は $c_0$ の選択で確保できる。$r$ が有界で $Y$ が小さすぎる場合は例外定数を大きくする。以後 $K$ 固定後に $c_0$ をさらに小さくする。

時刻 $i\le\lfloor\beta m\rfloor$ の乗数は $2^{-i/\beta+O(\sqrt{mr})}$、全加算項も接尾語の乗数を長さについて足して $\ll2^{O(\sqrt{mr})}$。従って $m/2\le i\le\lfloor\beta m\rfloor$ に $X$ を超えない。これ以降 $\tau$ まであっても $K\sqrt{mr}+1$ 手以内であり、$T(z)+1\le(3/2)(z+1)$ よりやはり $X$ を超えない。$m/2$ 手以内に指定された一親へ着く人は逆像の分岐数から $2^{m/2+1}$ 人以下。従ってこれらの例外外で $t(v)\le L$ なら
$$
 y=T^\tau v\le Y,\quad j=t(v)-\tau\le L-\beta m+K\sqrt{mr},\quad T^j y>X.
$$
従って $D_m(L)\le K' r$。$K'$ を $1/c_0$ 以上にも取って $r=D_m(L)/(2K')$ を使うと、$r\ge1$ なら $C_m(L)\ll2^{-c_3 D_m(L)}$。$r<1$ では $A_m(L)\ge1$ で足りる。

**人数の下界。** $D=D_{m+1}(L)\le\epsilon m$ としてよい。残りは $A_m(L)\le m+1$。$T^j y>2X$ の最小化対を取る。必要なら最初の奇数を通った直後まで進めて $3\nmid y$ とする。そこまでの半減では $2X$ を超えず、その直後の値も $\le2y$ なので、$j$ は増えず対数費用の増加は高々1。$H=2X$、$h=\log(H/y)$、$s=(\beta h+j-L)_+$ と置けば $s\le\sqrt{(m+1)D}$。$\epsilon$ が十分小さければ (T1) を使える。$L-j$ 手以内に $y$ に着き、それまで自分を一度も超えない人が $\ge X2^{-O(D)}$ 人いる。この後は全員が $j$ 手以内に自分を超え、親は $T^i y\ (1\le i\le j)$ のいずれか。$j\le L$ なので (T2) が出る。

## M695　線形期限で親を一つにする際の損失を消す

$\lambda>0$ 固定。ある $a=a(\lambda)>0$ に対し、十分大きい整数 $N$ で
$$
 \boxed{\min_{aN\le m\le N} A_m(\lambda m)
      \ll_\lambda D_N(\lambda N)\ll A_N(\lambda N).}                     \tag{T4}
$$
$D_N$ に $\lambda N$ を入れるとき、$j$ の超過は $(j-(\lambda-\beta)N)_+$ となる。$\lambda\le\beta$ なら $T^jy+1\le(3/2)^j(y+1)$ から $D_N\gg N$。以下 $b=\lambda-\beta>0$、$D=D_N(\lambda N)\le\epsilon_\lambda N$ としてよい。

上と同様に単元 $y$ を取り、初めて $2^N$ を超す $j$ まで縮める。$\log(y+1)\le D+1,\ j\le bN+\sqrt{ND}$。$M_i=\max_{0\le k\le i}\log T^ky$ とする。[M683](../local-sums-20270101/SPEED_JA.md) と同じく $M_i-M_{i-1}\ge\delta=1/(2b)$ となる最後の $i\le j$ を取る。なければ $M_j\le M_0+\delta j<N$ で矛盾。$r=M_i$ として
$$
 N/3\le N-\delta j\le r\le N+1,\qquad
 i\le j-(N-r)/\delta\le br+\sqrt{ND}+b .
$$
$2^{M_{i-1}}\le v<2^r$ の範囲は $y$ から見た最初の超過値が全て $T^i y$ である。長さは $\ge(1-2^{-\delta})2^r$、比は2以下なので高々二つの倍区間にまたがる。その一つの中に $[\xi H,H)$ が入るよう、固定 $1/2<\xi<1$ を1に十分近く選べる。倍区間の指数を $m$ とすれば $N/4\le m\le N$、$m=r+O(1)$。$h=\log(H/y)$ に対し $s=(\beta h+i-\lambda m)_+\le\sqrt{ND}+O_\lambda(1)$。区間を狭めた (T1) が十分小さい $\epsilon_\lambda$ で使え、少なくとも $2^{-O_\lambda(D)}$ の割合が同じ親を持つ。これで (T4) が従う。

## M696　小さくなる割合と、動かせる始点の対応

任意の非減少列 $1\le R_m=o(m)$ で $R_{2m}=O(R_m)$ とする。
$$
 \sigma_R=\sup_{K\ge1}\limsup_{j\to\infty}
   \frac1j\max_{1\le y\le 2^{K R_j}}\log T^j y .
$$
$1/0=+\infty$ の約束で
$$
 \boxed{ \inf\{\lambda>0:\liminf_m A_m(\lambda m)/R_m<\infty\}
                  =\beta+1/\sigma_R .}                                 \tag{T5}
$$
実際、左の条件下では (T2) により無限回、$\log(y+1)=O(R_m)$、$T^j y>2^m$、$j\le(\lambda-\beta)m+O(\sqrt{mR_m})$。$j\gg m$ は最大倍率から従う。倍増条件により $R_m\ll R_j$。逆に $\lambda>\beta+1/\sigma_R$ なら、ある $b<\lambda-\beta$ で無限回 $H=\log T^j y>j/b$、$\log(y+1)=O(R_j)$ が得られる。$N=\lceil H\rceil-1$ とすれば $N\asymp j$ で $D_N(\lambda N)=O(R_N)$。(T4) で得た $m$ にも $R_N\ll R_m$。これで (T5) を得る。$R_m=1$ では M684 の一次の上極限版である。$R_m=\log(m+1)$ では多項式の範囲の始点と、多項式の逆数以上の割合が対応する。

さらに
$$
 \sigma_{\rm sub}=\lim_{\eta\downarrow0}\limsup_{j\to\infty}
            \frac1j\max_{y\le2^{\eta j}}\log T^j y
$$
とすると、同じ証明で
$$
 \inf\{\lambda>0:\liminf_m A_m(\lambda m)/m=0\}=\beta+1/\sigma_{\rm sub}. \tag{T6}
$$
ここでは $j$ とともに $\log(y+1)=o(j)$ となる列を対角選択すればよい。$\sigma_{\rm sub}$ は、ある $K<\infty$ で全 $y,j$ に $T^j y\le (y+1)^K2^{\gamma j}$ が成立する $\gamma\ge0$ の下限でもある。実際、$\gamma>\sigma_{\rm sub}$ なら十分小さい $\eta$、十分大きい $j$ で $y\le2^{\eta j}$ のとき $2^{\gamma j}$ で足りる。他は最大倍率を $(y+1)^K$ に吸収できる。逆は対角列で直ちに従う。

**一つの無条件上界。** $a_0=\log(3/2)$ とする。$0\le u\le m$ で $L=(\beta+1/a_0)m-u$ なら
$$
 C_m(L)\ll 2^{-c u^2/m}.
$$
実際、$D_m$ で $\log(y+1)\ge a_0u/2$ か、$j>m/a_0-u/2$ かのいずれかなので (T2) を使う。$A_m(L)$ の1を定数に吸収した。この結果の期限係数は $\beta+1/a_0<7$ であり、[M692](../local-sums-20270101/SCAN_JA.md) の係数7まで届いていない。

## What this result does not prove

$\sigma_{\rm sub}=0$、固定した普通整数での正速度の排除、速度零の逃走の排除、非自明な正周期の排除はいずれも未解決。動く始点での上昇は、同じ普通整数での無限回の上昇を保証しない。定数は有効な小さい値に最適化しておらず、(T2) の有限計算だけから無限の上界を得ることもできない。文献上の優先性は未判定。
