# M700–703　軌道上の一意な切れ目と、早着確率の相対誤差

2027-01-01。一般証明候補、独立数学監査前、OPEN。proves_collatz=false。

$T(x)$ は偶数で $x/2$、奇数で $(3x+1)/2$。奇数上で $e(u)=v_2(3u+1),\ Uu=(3u+1)/2^{e(u)}$。$\log$ は底2、
$$
 \alpha=\log 3,\quad\mu=2-\alpha,\quad\beta=2/\mu,\quad
 \omega=\alpha\sqrt{2/\mu^3},\quad b=9/5 .
$$
$X=2^m$、$x$ は $[X,2X)$ の一様整数、$m$ は正整数。[M697–699](TILT_JA.md) を使う。以下で導く相対評価は [M293–294](../critical-moments-20261230/MODERATE_JA.md) の正規近似が相対精度で使える範囲を越え、指数部には二次より高い項も残す。

## M700　有限計算で決まる奇数

$x=2^j u$、$u$ 奇数と書く。$u_i=U^i u$ とし、1に着く場合は初めて着いた位置を含めてそこで打ち切る。
$$
 s_i=\sum_{k<i}e(u_k),\qquad N=\text{$s_i-bi$ が最大になる最初の $i$},
 \qquad Z=u_N,\qquad \tau=j+s_N .
$$
$s_0=0$。ここで $\tau$ は $T$ の時刻で、確率論の停止時刻だとは仮定しない。

1. $N$ は必ず存在し、$O(1+\log x)$ 回の $T$ で決められる。実際 $i$ までの全入力が3以上なので
$$
 s_i\le\log u+i\log(10/3),\qquad \log(10/3)<9/5.
$$
従って大きい $i$ で $s_i-bi<0$ である。途中のギャップを含めても上の評価で足りる。
2. 奇数 $z$ から同じ規則を用い $N=0$ となる集合を $\mathcal D$ とする。すなわち1まで、または永遠に $s_i\le bi$ が必要十分。必ず $Z\in\mathcal D$。
3. $z\in\mathcal D$ の逆ギャップ語 $w=(e_1,\ldots,e_n)$ を取り、[M697](TILT_JA.md) の $S_i,B_i,W_i$ を使う。条件
$$
  W_i>0\ (1\le i\le n),\qquad B_n\equiv z\bmod3^n,\qquad
  z=1,\ n>0\ \text{なら}\ e_1\ne 2                                      \tag{11}
$$
は、$x=2^{j+S_n-\alpha n}(z-B_n)$ がちょうど $Z=z,\ N=n$ を持つ正整数となるための逆語側の条件である。実際合同により $v_0=z,\ v_i=(2^{e_i}v_{i-1}-1)/3$ は正奇数で、順に $U$ で戻る。1の逆側で自己辺を外せば先に1を通らない。最大位置より前との比較は逆の全接頭語で厳密正、後との比較は $\mathcal D$ の弱い不等号である。$j$ は最初の半減数。$n=0$ も含めて重複なく全始点に対応する。
4. ある $\gamma>0$ があり、$\sum_{z\in\mathcal D}z^{-1+\gamma}<\infty$。実際 $2^l\le z<2^{l+1}$、$l\ge1$ なら最初の $l$ 手より早く1に着けない。$z$ が奇数なので時刻0に最初の奇数があり、時刻 $l$ 未満の奇数の個数 $q$ には $l\le s_q\le b q$ が成り立つ。$l$ ビットの偶奇語を各一度ずつ取ることと二項上側尾から、候補数は $O(2^{H_2(1/b)l})$。$0<\gamma<1-H_2(1/b)$ を取ればよい。

**実数の補正。** (11) において $H_i=z-B_i$ は
$$
                c z\le H_i\le z,\qquad
                H_i-H_n\ll 2^{-(b-\alpha)i}\quad(i\le n) .               \tag{12}
$$
後半は等比級数。前半は $A_i=3^i2^{-S_i}$ として $v_i=H_i/A_i$、$H_{i-1}/H_i=1+1/(3v_i)$ より従う。実際 $v_i\ge3$ ($i\ge1$) なのでまず $H_i\ge z(9/10)^i$。すると $v_i\ge z(2^b/(10/3))^i$ と指数的に増えるから逆数和が有界である。従って
$$
          \tau=m+\alpha N-\log z+O(1)                                  \tag{13}
$$
で、定数は全ての $z,j$ に共通。$N$ は初期の偶数除算数を含まない。

## M701　切れ目の分布

$P$ を (11) の最後の条件とする。有限語 $w$ の指定をさらに付けた M697 の $g_P(z)$ を $\nu_z([w])$ とする。これは有限測度を定める。実際、次の一手 $e$ の尾は $F_i(y)$ の一様有界性により $O_w(\sum_{e>k}3\cdot2^{-e})$ で、有限深さの整合性が極限にも残る。無限列には順に条件付き分布で延長できる。$\nu_z$ は (11) を満たす経路に集中する。
$$
             d(z)=\frac{2}{\mu\ln 2}\int\frac{d\nu_z}{H_\infty},
             \qquad H_\infty=\lim_i H_i .                              \tag{14}
$$
$z\notin\mathcal D$ には $d(z)=0$ を割り当てる。$\mathcal D$ の単元では $d(z)\asymp 1/z$。実際 M697 の最初の大きいギャップは1の禁止辺を避ける。3の倍数なら長さ1以上の合法語がなく $d(z)=0$。

次が成り立つ。
$$
 \Pr(Z=z)\ll1/z,\quad \Pr(Z=z)\to d(z),\quad\sum_z d(z)=1,\qquad
 \Pr(|\tau-\beta m|>\epsilon m)\ll_\epsilon e^{-c_\epsilon m}
       \quad(\epsilon>0).                                                \tag{15}
$$

**最初の上界。** $n,j$ を固定し、$t=S_n$ とする。候補は
$$
 t=m-\log z-j+\alpha n+O(1),\qquad
 \frac{\#\{x\}}X\le C\,2^{-j}z^{-1} f_n(z,t) .                           \tag{16}
$$
(12) と各語の重み $2^{-t}$ から従う。$n=0$ も同じ。任意の定数幅の区間 $I$ に対し $\sum_{l\ge0}\Pr(S_l-\alpha l\in I)\ll1$ が位置に一様。初訪問後の $k$ 手で再訪するには正の平均増分の和が区間幅以下となり、確率は指数的に小さい。$f_n=\pi_n+\sum_{i\le n}\Delta_i*\pi_{n-i}$ により (1) の絶対総和を使えば、(16) を $n,j$ で足してよい。特に $\Pr(Z>Y)\ll Y^{-\gamma}$ も得る。

**指数的に離れた時刻。** M698 (7) は全長を限定せず次も与える。小さい $\lambda\ne0$ に対し $K=\lfloor1/|\lambda|\rfloor$ として
$$
              F_n^\lambda\ll \exp(\epsilon_K n)\quad(n\ge0).             \tag{17}
$$
$P$ を外し、$K\le n\le3K$ では $H$ に対する比が有界。以後 (4) で残り $<K$ の寄与は $O(e^{-cn})$、他には (7) を使いそれまでの最大比を $1+\epsilon_K$ 倍すればよい。$H$ の正の下界は単元上で使う。従って $n=O(m)$ で $|t-2n|\gg_\epsilon m$ のときは、その差と同符号の十分小さい固定 $\lambda$ で $\psi(\lambda)=O(\lambda^2)$、$\epsilon_K=o(\lambda^2)$ を使えば $f_n(z,t)$ は指数的に小さい。$j+\log z>\epsilon' m$ は既に (16) で指数的に小さい。残りは $\epsilon'$ を十分小さくすれば、(13),(16) から $|\tau-\beta m|>\epsilon m$ で上の大きなずれが必要である。$n=O(m)$ は M700、$z^{-1}$ は $\mathcal D$ で足せる。

**極限の計算。** $z,j$ を固定。$n=m/\mu+O(\sqrt m)$ の各 $n$ で、固定逆接頭語 $w$ を課して M699 (8) の $\lambda=0$ を使う。重み $2^{t-\alpha n-m}$ と条件 $1\le2^{j+t-\alpha n-m}H_n<2$ を掛ける。$H_n$ は (12) で $H_{|w|}$ に置き換え、端点を上下から挟める。$w$ は固定長でも無限種類だが、有限部分を取れば、残りの質量は $P$ にその補集合を課した (8) により、中心で同じくその $\nu_z$ 質量の定数倍に抑えられる。

$t$ について和を取ると、$H$ を固定したときの位相平均は $2^{-j}/(H\ln2)$ となる。実際 $a=\{m+\alpha n\}$ について
$$
 \int_0^1\sum_{k\in\mathbb Z}2^{k-a}\mathbf1_{1\le 2^{j+k-a}H<2}\,da
                =2^{-j}/(H\ln2).
$$
$\alpha$ は無理数で、長さが発散する任意の連続整数列でこの平均に近づく。各非零周波数で幾何級数を長さで割り、区間は連続関数で挟めばよい。$\pi_n(t)$ は $t=m+\alpha n+O_{z,j}(1)$ で $(4\pi n)^{-1/2}\exp(-(m-\mu n)^2/(4n))$ と中心で漸近同値。$n$ の正規化位置を短い区間に分けると位相平均が使え、正規核の全質量は $1/\mu$。中心から $D\sqrt m$ より遠い寄与は $D\to\infty$ で消える。実際 (16) の畳み込み表示で $i$ とその総和を固定有限集合に切れる。残りは区間再訪上界と (1) で一様に小さい。残したものには二項係数の一点上界 [M238 (18)](../ordinary-traces-20261230/CLOCK_JA.md) を使う。最後に接頭語の長さを増し、$\sum_j2^{-j}=2$ と (16) を使えば (14),(15) が従う。同じ証明で $x/X$ を固定部分区間に限ればその長さを掛ける。

## M702　正規分布から外れる早い側の尺度

$\sqrt m\ll s$ をここでは **$s/\sqrt m\to\infty$** の意味で使う。以下 $s\le m\exp(-200\sqrt{\ln m})$ とする。$s$ は実数でよい。
$$
 n_0=m/\mu-s/\alpha,\quad
 2+\psi'(\lambda)=\alpha+m/n_0,\quad
 d=\mu\lambda+\psi(\lambda),\quad I=\lambda m-d n_0,\qquad
 \mathcal R_m(s)=\frac{\mu e^{-I}}{d\sqrt{2\pi n_0\psi''(\lambda)}} .       \tag{18}
$$
$\psi''(0)=2$ なので正の小さい解が一意で、$\lambda\asymp d\asymp s/m$。
$$
 I\sim s^2/(2\omega^2m),\quad \partial_s I=d/\alpha\sim s/(\omega^2m),
 \quad \frac{\mathcal R_m(s+v m/s)}{\mathcal R_m(s)}
       \longrightarrow e^{-v/\omega^2}                                 \tag{19}
$$
は有界な $v$ に一様。実際 $\lambda\sim\mu^2 s/(2\alpha m)$ で、$I$ の $\lambda$ 微分は零。係数の比は1に近づく。$s=o(m^{2/3})$ なら $I=s^2/(2\omega^2m)+O(s^3/m^2)$ により $\mathcal R_m(s)\sim F(-s/(\omega\sqrt m))$。$F$ は標準正規分布関数。より外側では (18) をそのまま使う。

## M703　早着後に見える出力の割合

任意の固定区間 $J\subset[1,2)$ で
$$
 \boxed{\sum_z\left|
 \frac{\Pr(Z=z,\ x/X\in J,\ \tau\le\beta m-s)}{\mathcal R_m(s)}
                   -|J|d(z)\right|\longrightarrow0 .}                  \tag{20}
$$
特に早着確率は $\mathcal R_m(s)$ と漸近同値。さらに任意の固定 $C>0$ に対し $z\in\mathcal D$ で
$$
 \Pr(Z=z,\ \tau\le\beta m-s+C(1+\log z))
      \ll_C \mathcal R_m(s)\,z^{-1+C'\lambda}.                            \tag{21}
$$
ある定数 $C'=C'(C)$ を取る。

**傾斜と打切り。** (13) から (21) では $n\le n_0+O_C(1+\log z)$。各項で
$$
 f_n(z,t)=f_n^\lambda(z,t)\exp\{-I-d(n_0-n)+\lambda(j+\log z+O(1))\}.     \tag{22}
$$
これは (16) の総和 $t$ を代入するだけの恒等式。$n\ge n_0/2$ は M699 (8) より $f_n^\lambda\ll m^{-1/2}$。ここで $n\asymp m$、$\lambda\asymp s/m$ より (10a) を満たす。$n<n_0/2$ は (17) で $O(1)$、$d n_0\gg\sqrt m$ で十分小さい。幾何級数の和は $O(1/d)$。従って (16) で $j$ ごとに $2^{-j}e^{\lambda j}$ を掛けた形で (21) が出る。$\sum_{z\in\mathcal D}z^{-1+\gamma}<\infty$ なので (20) では $z,j$ を固定すれば十分である。

**先頭係数。** 固定した $z,j$ で $n$ の上限を $n_0$ に置き換える費用は端の $O_z(1)$ 項だけで、$\mathcal R_m(s)$ で割ると $O_{z,j}(d)$。$n_0-n>A/d$ の相対寄与は $O_{z,j}(e^{-A})$。残した範囲で $t-n(2+\psi'(\lambda))=O_{A,z,j}(1/d)=o(\sqrt m)$ だから、傾けた幾何分布の和の二項係数表示と Stirling から一様に
$$
 \pi_n^\lambda(t)\sim(2\pi n_0\psi''(\lambda))^{-1/2}.
$$
M699 (8) の誤差はこの大きさの $o(1)$ 倍である。M701 と同じ接頭語による挟み込みで $H_n$ を扱い、$d(n_0-n)$ を固定幅に細分すると、各区間には発散する個数の連続する $n$ がある。従って同じ位相平均が使える。$n$ に関する重み $e^{-d(n_0-n)}$ の和は、最後に $A\to\infty$ で $1/d$ と漸近同値。$J$ の長さと (14) が残り (20) を得る。

**1の初到達と全合流類。** $\tau_1$ を初めて1に着く時刻（未到達は無限大）とし、$C$ は軌道がどこかで合流する同値類とする。$Z$ と本人は同じ類なので (15) による自然密度は $d_C=\sum_{z\in C}d(z)$。自然密度への移行は $[1,X)$ を倍区間で切り、部分区間版を使えばよい。早着集団でも任意の類の合併が同じ極限割合を持つ。特に
$$
              \boxed{\Pr(\tau_1\le\beta m-s)\sim d_{[1]}\,\mathcal R_m(s).}       \tag{23}
$$
実際 $\tau_1=\tau+\tau_1(Z)$。固定した $z$ で有限のずれは (19) で消え、(21) で残りを捨てられる。$1\in\mathcal D$ より $d_{[1]}>0$。さらに $\tau_1$ の代わりに $q_{\lfloor\beta m\rfloor}(x)$ を使うときは、切れ目が1への初到達と一致するとは限らないので別の比較が要る。

## What this result does not prove

$d_{[1]}=1$、全初期値での1への到達、全ての線形の早着期限での相対近似、傾けた法の任意の固定パラメータでの一様性は示していない。早着者に占める各類の割合が全体と一致することだけでは、他の類を排除できない。
