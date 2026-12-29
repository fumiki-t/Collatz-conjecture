# M218–M220　全ての終点で保証できる奇数比率のしきい値

2026-12-30。OPEN、独立監査前。proves_collatz=false。[M216–M217](HAMMING_JA.md) で得た対数平均から、全ての剰余での下界へ移す。[M199](REGULARITY_JA.md) の絶対連続性も外部の混合定理もこの経路には使わない。

$n$ 個の奇数を含む最短の逆経路の最悪長 $L_n$ と、源も単元に限る最悪長 $U_n$ は [M162](../extra-odd-20261229/NEGATIVE_JA.md) の定義。$H_2$ を二進エントロピー、$\alpha=\log_2 3$ とする。
$$
 H_2(p_*)=\alpha p_*,\quad 1/2<p_*<1,\qquad u_*=1/p_*.
$$
$p_*\simeq0.60908977,\ u_*\simeq1.64179412$。以後この稿では自然対数を $\ln$ と書く。$p_*$ は文字の最大確率を表さない。

## M218　小さい一語と全剰余の下限を両立する

任意の固定 $0<\theta<p_*$、$d=1/\theta$ を取る。$B$ は十分大きい固定整数であり、$L=3^B$、$T=\lceil dB\rceil$。先頭ギャップが奇数の $B$ 個のギャップからなる語 $g$ に対し、
$$
 F_g(z)=B_B(g)+3^B 2^{-S(g)}z,\qquad
 f_g(x)=(F_g(2+3x)-2)/3.
$$
$B_B(g)=\sum_{i=1}^B3^{i-1}2^{-S_i}$、$S=S_B$。$f_g$ は定数項が三進整数で、線形係数は $L2^{-S}$。これらを独立に順次合成すると、法 $L^m$ の出力は先頭 $m$ 語だけで決まる。

[M217](HAMMING_JA.md) の主分布 $P$ は最初の3ギャップが $1,2,1$、総和 $T$ の一様分布。語数 $N=\binom{T-5}{B-4}$ は
$$
 B^{-1}\ln N\longrightarrow h(\theta)
 =-\ln\theta-\frac{1-\theta}{\theta}\ln(1-\theta)>\ln3 .
$$
$P^+$ は補正像、$R,R^+$ は同稿の (4a) の構成による固定総和 $T'=6B+15$ の法とその補正像。補正は単射で総和を変えない。$c=1/(4L)$ とする。

初めから
$$
 \max(0,h(\theta)-\ln3-\tfrac12\ln2)<\gamma<h(\theta)-\ln3
$$
を固定し、$a=\exp(-\gamma B)$ とする。独立な各組の分布を
$$
 Q=(1-3a)P+aP^++aR+aR^+,\qquad \eta=3a
$$
とし、像の法を $\lambda$、法 $L^m$ の質量を $\lambda_m$ と書く。同じギャップ語が複数成分から現れたら質量を足して扱う。(4a) から
$$
 \min_x\lambda_1(x)\ge A:=\frac{a(1-c)}{L},\qquad
 \max_g Q(g)\le p:=\frac1N+\frac{5a}{2L\,2^{B-3}}<A. \tag{23a}
$$
最後は $\gamma<h(\theta)-\ln3$ により十分大きな $B$ で成立する。また $\gamma$ の下限より $\gamma+\ln3+\ln2>h(\theta)$ なので
$$
 -B^{-1}\ln p\longrightarrow h(\theta). \tag{23b}
$$
各段階で $R$ 成分だけを残しても次の指定した一組の確率は少なくとも $A$。過去の語を全て知っても、未知の次の組に掛かる単元と繰り上がりは剰余を並べ替えるだけだからである。従って $\lambda_m(x)\ge A^m$。任意の低位 $m$ 組の下で次の $l$ 組は $\lambda_l$ の単元アフィン像の混合である。

**負次数の移植。** [M217](HAMMING_JA.md) による対数平均の上界を
$$
 L^{-m}\sum_x-\ln\lambda_m(x)\le m(\ln L+\tau)+o(m),\qquad
 \tau=-\ln(1-\eta)
$$
とする。すると
$$
 \boxed{\liminf_m m^{-1}\ln\min_x\lambda_m(x)\ge-\ln L-\tau.} \tag{24a}
$$
以下、$s>0$ 固定で $c_m=\sum_x\lambda_m(x)^{-s}$ とする。劣乗法性から $\ell=\lim m^{-1}\ln c_m$ が存在する。もし $\ell>(1+s)\ln L+s\tau$ なら [M196](ENTROPY_JA.md) の (2) の指数利得が得られる。ここで桁数は $B$ の倍数、分割のずれは [M202 の区切り位置](BLOCKS_JA.md) の証明だけを使う。実際、良い履歴での (3) の上界を自然対数で長さ $l$ 組につき $l((1+s)\ln L+s\tau)+o(l)$ にすれば、仮定した $\ell$ との間に正の差が残る。他の履歴の上界は $\ln c_l$ のままでよい。

この利得を矛盾に導く。先頭 $m$ 組の低位 $x$ とギャップ総和 $t\le m\max(T,T')$ に条件付ける。$k=Cm$ 組を後続とし、$C$ は $B$ ごとに十分大きい固定整数に選ぶ。異なる先頭語の残りの平行移動は法 $L^k$ で相異なる。これは $t$ 固定での [M197](CYLINDERS_JA.md) の分離による。実際、正規化前の差は二つの $B_{Bm}$ の差で、$2^t$ を掛けた絶対値は $3^{Bm}2^t$ 未満である。

$x$ の下での $t$ の確率が $\exp(-\epsilon m)$ 以上ならば、その組内の各語の条件付き確率は $\exp(\epsilon m)(p/A)^m$ 以下である。$\epsilon$ を十分小さくしておけば指数的に小さい。残る $t$ は $O_B(m)$ 個で条件付き総質量は指数的に小さい。よって単元倍を戻して畳み込みの利得と凸性を使うと $c_{m+k}\le c_m c_k\exp(-\xi m)$、$\xi>0$。$\ell$ の定義と矛盾する。ゆえに $\ell\le(1+s)\ln L+s\tau$、$s\to\infty$ で (24a)。

## M219　桁だけでなく総手数も制御する

$R,R^+$ の総和 $T'$ は $O(B)$ だが主分布の総和 $T$ を超え得る。所与の剰余に落ちる語だけを見ても、総手数が過大な部分を除けることを示す。一組の付加費用を
$$
 D(g)=\max(S(g)-T,0),\qquad \zeta=\min(1,\gamma/16),\qquad
 Z=\sum_g Q(g)e^{\zeta D(g)}
$$
とする。$B\ge8$ なら $T'\le8B$ なので
$$
 1\le Z=1-2a+2ae^{\zeta\max(T'-T,0)}\le 1+2e^{-\gamma B/2}.
$$
傾斜後の $Q'(g)=Q(g)e^{\zeta D(g)}/Z$ は、総和が各成分で一定なので $P,P^+,R,R^+$ の混合係数だけを変えたもの。各組でどの成分を使ったかに条件付ける。任意の固定した成分列の下で各組は独立、組ごとの総和は固定され、各成分の一語最大確率は $1/L$ 以下である。従って M216 の (2) で法 $L^m$ の所与の点の質量は列によらず $L^{-m}\exp(o_m(m))$ 以下。成分列で平均すると $Q'$ に対しても同じ上界で、成分列の個数は掛からない。

総手数が $(T+\varepsilon B)m$ を超えれば $\sum_j D(g_j)>\varepsilon Bm$ なので、総手数が $(T+\varepsilon B)m$ を超えて所与の $x\bmod L^m$ に落ちる $Q$ 質量は
$$
 \le e^{-\zeta\varepsilon Bm} Z^m L^{-m}e^{o_m(m)} .
$$
任意の固定 $\varepsilon>0$ に対し、まず $B$ を十分大きく固定すれば $\zeta\varepsilon B>\ln Z+\tau$。従って (24a) の下界はこの例外を引いても指数の意味で保存される。

**語数への変換。** 各語の質量は (23a) の $p$ を使って $p^m$ 以下。従って全ての $x$ で、$mB$ 個の奇数操作、総手数 $(T+\varepsilon B)m$ 以下の有効な逆語が少なくとも
$$
 \exp\left(m[-\ln p-\ln L-\tau-o_m(1)]\right)
$$
個ある。根は $y=2+3x$ で終点は単元を保つ。任意の $y\equiv1\bmod3$ に対しても、最初に逆向きに倍加を一手入れれば同じ評価となる。

**結論。** [M200](TREES_JA.md) の $q+z=D\to\infty,\ q/D\to w$、任意の $0<w<p_*$ について
$$
 \boxed{\lim\frac1D\log_2\min_{3\nmid y}R^*(q,z;y)
 =\lim\frac1D\log_2\min_{3\nmid y}R(q,z;y)=H_2(w)-\alpha w.} \tag{25}
$$
実際 $w<\theta<p_*$ に取り、$\varepsilon$ を小さく $B$ を大きくして $T/B+\varepsilon<1/w$。$m=\lfloor q/B\rfloor$ 組の後の $q-mB$ 個の奇数は一つあたり4手以内で単元を保てる。長さを合わせる末尾の倍加を入れる。異なる先頭語は同じ長さで異なる源を与える。$D\to\infty$ の後に $B\to\infty$、$\theta\downarrow w$ として (23b) を使えば、下界の指数は $w(h(w)-\ln3)/\ln2=H_2(w)-\alpha w$ に近づく。最小値の上界は全単元で平均すれば足りる。$q\ge1$ のとき枝刈り後は $\binom Dq3^{-q}$、枝刈り前はその $3/2$ 倍である。

(25) は $w=1/4$ を含むので、M201 の下界にもなる。M162 の $a_D$ と合わせて
$$
 \boxed{\lim_{n\to\infty}L_n/n=\lim_{n\to\infty}U_n/n=u_*,
 \qquad \lim_{D\to\infty}a_D/D=p_*.} \tag{26}
$$
任意の $w<p_*$ で (25) の指数は正、従って全ての十分大きい $D$ で $a_D\ge\lfloor wD\rfloor$。逆向きは [M163](../extra-odd-20261229/NEGATIVE_JA.md) の $\binom{L_n}n\ge2\cdot3^{n-1}$。臨界点そのものに (25) を適用していない。実際 $q=\lceil p_*D\rceil$ では平均が0に近づき、やがて最小値は0になる。

## M220　総手数の厳密指定と最小質量の全域

**余りを末尾2回の奇数だけで調整できる。** 単元 $v$ から手数 $l\ge19$ を使い、最後の奇数直後で所定の単元 $r\bmod3$ に着きたいとする。
$$
 2^b\equiv2^lv-3-9r\pmod{27}
$$
を満たす $1\le b\le18$ がある。右辺は単元で、2の位数は18。$a=l-b\ge1$ で $2^av\equiv1\bmod3$、途中は単元で、
$$
 R_b(R_a(v))=(2^lv-2^b-3)/9\equiv r\bmod3.
$$
従って (25) の証明で $m=\lfloor(q-2)/B\rfloor$ とし、最後の2回以外を先に作っておく。余りは線形に大きいのでこの調整が可能である。$S_q=D$ を厳密に指定し、源の単元桁も指定してなお (25) と同じ最小指数を得る。上界は条件を外せばよい。

**幾何分布の最小原子。** 任意の固定 $0<\theta<1$ について [M197](CYLINDERS_JA.md) の法で
$$
 \boxed{\lim_{n\to\infty}\left(\min_{3\nmid y}\mu_{\theta,n}(y)\right)^{1/n}
 =\begin{cases}
 1/3&0<\theta\le p_*,\\
 \theta(1-\theta)^{u_*-1}&p_*<\theta<1.
 \end{cases}} \tag{27}
$$
$u>u_*$ に対し直前の結論を $D=\lceil un\rceil,\ q=n$ に使い、一語の重みを掛ける。最小質量の自然対数を $n$ で割った下極限は
$$
 \ge f(u)-\ln3+\ln\theta+(u-1)\ln(1-\theta),
 \qquad f(u)=u\ln u-(u-1)\ln(u-1).
$$
右辺の導関数は $\ln(u(1-\theta)/(u-1))$。$\theta<p_*$ なら $u=1/\theta$、それ以外なら $u\downarrow u_*$ で (27) の下界を得る。

上界は初めの範囲では平均。$\theta>p_*$ なら $1/\theta<v<u_*$ を取る。$S_n\le vn$ を満たす全語は $\binom{\lfloor vn\rfloor}n$ 個しかなく、法 $3^n$ の単元の指数的に小さい割合しか覆わない。残る単元で平均すると最小値は高々 $O(3^{-n})\Pr_\theta(S_n>vn)$。後者の確率は
$$
 \sum_{l>vn}\binom{l-1}{n-1}\theta^n(1-\theta)^{l-n}
 \le\exp\{n[f(v)+\ln\theta+(v-1)\ln(1-\theta)+o(1)]\}.
$$
隣接項比は $l(1-\theta)/(l-n+1)$ で1より一定量小さい。$v\uparrow u_*$ として一致する。

**ほとんど全ての単元と全負次数。** (27) の右辺を $m_\theta$ とする。単元上の一様確率で、任意の固定 $\epsilon>0$ に対し $\mu_{\theta,n}(y)>(m_\theta e^\epsilon)^n$ となる割合は指数的に小さい。前半は平均と Markov、後半は前段で短い語を除き $v$ を十分 $u_*$ に近く固定してから同様にする。従ってほとんど全ての単元で $n$ 乗根は $m_\theta$ に収束する。さらに任意の $s>0$ で
$$
 \lim_n\frac1n\ln\sum_{3\nmid y\bmod3^n}\mu_{\theta,n}(y)^{-s}
 =\ln3-s\ln m_\theta .
$$
上界は最小値、下界は上の割合の補集合で和を取る。

**固定整数への帰結。** [M208–M210](CUT_JA.md) の $A_n(y)$ に (27) で $\theta=3/4$ を用いる。全単元での最小値は
$$
 \min_{3\nmid y} A_n(y)=2^{-(\chi_*+o(1))n},\qquad
 \chi_*=2(u_*-\alpha)=0.11366324\ldots .
$$
M210 の最後の $\chi$ を $\chi_*$ まで下げられる。特にどの固定正整数でも、$E_j\ge 2^{-(2\chi_*+o(1))j}$。非反復を仮定すれば $E_j\ge 2^{-(\chi_*+o(1))j}$。これは最悪の三進単元での評価であり、実際の軌道に沿う最適指数とは限らない。

**全員一律の方法の限界。** (26) により [M164](../extra-odd-20261229/NEGATIVE_JA.md) の $c$ は外部入力を使わず任意の $0<c<p_*-1/2$ まで取れる。しかし $p_*<1/\log_2 3$。少なくとも臨界の奇数率が必要な非反復軌道に一様保証をそのまま使うことはできない。M162 はこの領域の各手数について終点が2の冪の実例すら与える。

## What this result does not prove

(26) の収束速度、臨界窓での二次項、単元ごとの最適次数は得ていない。$\theta$ や $B$ を $n$ と同時に動かしていない。M220 は同じ $x$ の軌道が各深さの最悪例となることも、それを避け続けることも示していない。非自明周期と逃走の可能性はいずれも残る。
