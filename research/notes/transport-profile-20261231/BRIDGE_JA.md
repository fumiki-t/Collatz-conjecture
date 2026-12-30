# M512–M513　逃走する合流類の各段における重みと符号の相殺

2026-12-31。OPEN、独立数学監査前。proves_collatz=false。

[M498–501](TRANSPORT_JA.md) と [M493–497](../adjacent-labels-20261231/ESCAPE_JA.md) の記号を使う。以下は逃走する合流類 $C$ があればその各々に成り立つ必要条件である。正奇数上の $U(v)=(3v+1)/2^{e(v)}$、$e(v)=v_2(3v+1)$ に対し、類内で一本の軌道 $y_j=U^j(y_0)$ を取る。$U^m(v)=y_j$ なら $\lambda(v)=m-j$ として
$$
 A_l=\{v\in C:v\ \text{奇数},\ \lambda(v)=l\},\quad
 t(v)=\frac{3v}{3v+1},\quad
 \eta(v)=\prod_{i\ge0}t(U^i v),\quad
 w(v)=\frac{\eta(v)}v .
$$
逃走軌道上では同じ点を繰り返さないので $\lambda$ は一意、$\lambda(Uv)=\lambda(v)-1$。M236 の逆数和の評価で $\eta(v)>0,\ \eta(y_j)\to1$。$h_m(v)=\rho_m(v)/v,\ h(v)=\rho^\circ(v)/v$ とする。$b_C=\lim_j h(y_j)>0$、$P_C(l)=\sum_{v\in A_l} w(v)$ は各固定 $l\in\mathbb Z$ に対して定義され、$l\to-\infty$ で0、$l\to+\infty$ で $b_C$ へ近づく。全変動ノルムは座標の絶対値和とする。

## M512　全ての深さに同時に使える近似

各 $A_l$ に確率分布
$$
 \sigma_l(v)=\frac{\eta(v)h(v)}{b_C}\quad(v\in A_l)
$$
があり、$U$ で押し出すとちょうど $\sigma_{l-1}$ となる。全ての整数 $l$ と $m\ge1$ で
$$
 \boxed{\frac{P_C(l+m)}{b_C}
 =\mathbb E_{\sigma_l}\frac{\rho_m(v)}{\rho^\circ(v)}.} \tag{1}
$$
比は単元上だけで読めばよい。$c_0$ を [M481](../adjacent-labels-20261231/POINT_JA.md) の全単元での下界とする。各 $j\ge1$ で
$$
 \boxed{
 \sup_{m\ge1}\left|\frac{h_m(y_j)}{h(y_j)}
                  -\frac{P_C(m-j)}{b_C}\right|
 \le\frac3{c_0}\left(1-\frac{\eta(y_j)h(y_j)}{b_C}\right)
 \longrightarrow0.} \tag{2}
$$
特に一つの固定したずれの極限から、深さの両端を含む共通の近似が得られる。

**証明。** M493 (5) の $h$ 版と $\eta(v)=t(v)\eta(Uv)$ から
$$
 \eta(y)h(y)=\sum_{U(v)=y}\eta(v)h(v).
$$
$y=y_j$ から $j+l\ge0$ 段下ろす。$U^{j+l}v=y_j$ を満たす集合は $j$ とともに増加して $A_l$ を尽くす。左辺は $b_C$ に近づくので単調収束により全質量は1。上の一段の式は押し出しの等式でもある。非単元では $h=0$ だから $\sigma_l$ は単元に集中する。同じ議論を $h_m$ から $h_0(v)=1/v$ に下ろすと
$$
 \eta(y)h_m(y)=\sum_{U^m(v)=y} w(v).
$$
$y\in A_l$ で足せば右辺は $P_C(l+m)$。非単元は $m\ge1$ なら左辺が0なので (1) を得る。$m=0$ として (1) を適用してはいけない。$3\mid v$ でも $w(v)>0$ である。

M493 の証明から単元上の比 $\rho_m/\rho^\circ$ は $0$ と $3/c_0$ の間。$l=-j$ で $\sigma_{-j}$ における $y_j$ の質量は $\eta(y_j)h(y_j)/b_C$ である。$j\ge1$ なら $y_j$ は単元。この点での値と全体の平均の差が (2) である。さらに、$A_l$ 上の重み $w$ による法に対して
$$
 \sum_{v\in A_l}\frac{w(v)}{P_C(l)}\,\rho^\circ(v)=\frac{b_C}{P_C(l)}. \tag{3}
$$
全ての $l$ で $P_C(l)>0$。実際 $\sigma_l$ は確率であり、各 $v$ で $\rho^\circ(v)$ は有限。従って $l\to-\infty$ のとき (3) は発散する。通常の三進一様平均をこの領域で代用できない理由の一つである。

## M513　正の大きい段での総手数と三進下位桁

$v\in A_l$ とする。$U^{j+l}v=y_j$ を満たす $j$ に対して
$$
 s(v)=\sum_{i=0}^{j+l-1}e(U^i v)-s_j,\qquad
 s_j=\sum_{i=0}^{j-1}e(y_i).
$$
$j$ を大きくしても両方に同じ長さが追加されるので、$s(v)$ は一意な整数。$w(v)=3\cdot2^{-e(v)}w(Uv)$ より
$$
 w(v)=3^l 2^{-s(v)}w(y_0). \tag{4}
$$
各整数 $l\ge1$ で $\pi_l(s)=2^{-s}\binom{s-1}{l-1}$（$s<l$ では0）は公平な独立ビット列の第 $l$ 奇数操作までの総手数分布。$0\le H\le\lfloor l/700\rfloor$ として
$$
 Q_{l,H}(s,a)=\sum_{\substack{v\in A_l,\ s(v)=s\\v\equiv a\bmod 3^H}} w(v).
$$
このとき
$$
 \boxed{\sup_{0\le H\le\lfloor l/700\rfloor}
 \sum_{s\in\mathbb Z}\sum_{a\bmod3^H}
 \left|Q_{l,H}(s,a)-3^{-H}b_C\pi_l(s)\right|\to0.} \tag{5}
$$
各項を $P_C(l)$ で割ると、確率分布での積近似も得られる。さらに全ての逃走類から代表を一つずつ固定し、(5) の左辺をこれらの類について足しても極限は0となる。仮に逃走類が存在しない場合は空和とする。

### 固定した目標への補題

正の非周期奇数単元 $y$ を固定する。$U^n(v)=y$ の各奇数 $v$ に対し、そこまでの総手数 $t=\sum_{i<n} e(U^i v)$ と剰余 $a=v\bmod3^H$ 別に $3^n2^{-t}$ を足した質量を $F_{n,H}(y;t,a)$ とする。すると $0\le H\le n/700$ で一様に
$$
 \sum_{t,a}\left|F_{n,H}(y;t,a)-3^{-H}\rho^\circ(y)\pi_n(t)\right|\to0 .\tag{6}
$$

[M234 (7)](../ordinary-traces-20261230/LOCAL_JA.md) の直線制限 $\mathcal G_n(B)$ を逆ギャップ列に課す。定数 $B$ を固定し、同稿の傾きは M481 に合わせる。$S_i$ は逆順での第 $i$ 奇数操作までの総手数、$B_n=\sum_{i=1}^n3^{i-1}2^{-S_i}$、$S_n=t$。合法な $v$ は $2^t3^{-n}(y-B_n)$ なので、制限内の質量は同稿の記号で
$$
 F_{n,H}^{[B]}(y;t,a)=3^{-H} f_{n,H}(y-3^n2^{-t}a,t).
$$
総手数を残すことで、必要な剰余を正確に一つ指定できる。$|t-2n|\le D\sqrt n$ に限ると M234 (7) 第三式で $f_{n,H}$ を $f_{n,0}(y,t)$ に替える費用は、$a$ について平均した後 $t$ を足して $O_{B,D}(n^{-1/2}(\ln(n+2))^{3/2})$。さらに同第一式で $g_B(y)\pi_n(t)$ に替えられる。一方、この範囲の外側では $a$ を足した質量がちょうど $f_{n,0}(y,t)$。比較分布ともども M234 (7) 第一式と $\operatorname{Var}S_n=2n$ で、外側の総質量の上極限は $O_B(D^{-2})$。$D\to\infty$ で制限内の主張を得る。

$F_{n,H}$ と $F_{n,H}^{[B]}$ は非負で前者が後者以上。従って差の絶対値和は総質量の差であり、[M483](../adjacent-labels-20261231/POINT_JA.md) と M234 より極限は $\rho^\circ(y)-g_B(y)$。$B\to\infty$ で (6) が従う。ここでは全剰余の平均を保持しており、$H$ とともに縮む一つの剰余での相対誤差を主張しない。

### 合流類への移送

$j\ge1$ をまず固定し、$Q_{l,H}$ のうち $U^{j+l}v=y_j$ の部分だけ取る。$n=j+l$ として、その質量は
$$
 w(y_j)F_{n,H}(y_j;s+s_j,a)
$$
に等しい。(6) より、絶対値和の誤差 $o_j(1)$ で
$$
 \eta(y_j)h(y_j)3^{-H}\pi_{l+j}(s+s_j)
$$
に換えられる。固定 $j,s_j$ では $\sum_s|\pi_{l+j}(s+s_j)-\pi_l(s)|\to0$。実際、$\pi_{l+j}=\pi_l*\pi_j$、$\pi_l$ は単峰で最大値 $O(l^{-1/2})$ なので、整数 $k$ だけ平行移動したときの絶対値和の差は $\ll |k|/\sqrt l$。$k=s_j-S_j$ として $\pi_j$ で平均すればよい。

残りの実際の質量は $P_C(l)-\eta(y_j)h_{l+j}(y_j)$ で、その極限は $b_C-\eta(y_j)h(y_j)$。よって (5) 左辺の上極限は $2\{b_C-\eta(y_j)h(y_j)\}$ 以下。$j\to\infty$ で消える。最後に (1) で $m=1$ として $P_C(l)\le 3b_C/c_0$、M493 より $\sum_C b_C\le \tfrac12\ln(4/3)$。従って類についても優収束が使える。

### 符号の相殺とその限界

$\chi(v)=\mathbf1_{\{v\equiv2\bmod3\}}-\mathbf1_{\{v\equiv0\bmod3\}}$ とすれば、$\rho_1=1+\chi$。従って
$$
 P_C(l+1)-P_C(l)=\sum_{v\in A_l}w(v)\chi(v).
$$
(5) より $l\to+\infty$ で、$0\le H\le\lfloor l/700\rfloor-1$ の範囲に一様に
$$
 \sum_{s\in\mathbb Z}\sum_{a\bmod3^H}
 \left|\sum_{\substack{v\in A_l,\ s(v)=s\\
 \lfloor v/3\rfloor\equiv a\bmod3^H}}w(v)\chi(v)\right|\to0.
$$
実際、下 $H+1$ 桁での二剰余 $3a+2$ と $3a$ の比較で、主項が等しいためである。符号の正側と負側は各々 $b_C/3$ に近づく。$s(v)$ は (4) により一つの $A_l$ 内で重みを指定することと同値。従って大きく異なる重みや他の段を混ぜなくてもこの相殺が成立する。

### 同じ三進近似を $\sigma_l$ に移す

$H=0$ での $\rho_0$ は1。次の二つも成立する。
$$
 \begin{split}
 &\sup_{0\le H\le\lfloor l/700\rfloor}\sum_{s,a}
 \left|\sigma_l\{s(v)=s,\ v\equiv a\bmod3^H\}-
 \pi_l(s)\,3^{-H}\rho_H(a)\right|\to0
 \qquad(l\to+\infty),\\
 &\sum_{v\in A_l} w(v)
 \sup_{m\ge M}\left|\rho_m(v)-\rho^\circ(v)\right|\to0
 \qquad(l,M\to+\infty).
 \end{split}\tag{7}
$$
第二式で上限は和の内側に取れる。$b_C$ で割れば $\sigma_l$ に関する比の誤差の平均であり、各 $v$ ごとに異なる深さを選んでもよい。

**第一式。** $\mathbb Z_3$ の Haar 確率を $\pi$ とする。任意の固定された連続関数 $f$ で $Q_{l,H}$ の和の各項に $f(v)$ を掛けたものは、(5) と同じ絶対値和で
$$
 b_C\pi_l(s)\int_{a+3^H\mathbb Z_3} f\,d\pi
$$
に近づく。実際、$f$ を固定した下 $K$ 桁の関数で一様近似し、$\max(K,H)$ 桁で (5) を使い、不要な桁を足し戻す。誤差は $\|f\|_\infty$ と $P_C(l)$ の有界性で制御できる。まず $f=g_B$ に適用する。$0\le g_B\uparrow\rho^\circ$、M481 より $\int\rho^\circ\,d\pi=1$ だから
$$
 \lim_{l\to+\infty}\sum_{v\in A_l}w(v)\{\rho^\circ(v)-g_B(v)\}
 = b_C\left(1-\int g_B\,d\pi\right)\xrightarrow[B\to\infty]{}0.
 \tag{8}
$$
左辺で $\sum w\rho^\circ=b_C$ を用いた。従って両辺とも $f=\rho^\circ$ に替えられる。$\int_{a+3^H\mathbb Z_3}\rho^\circ\,d\pi=3^{-H}\rho_H(a)$ であり、$b_C$ で割れば第一式となる。

**第二式。** M483 の証明を $v$ 一様な形で使う。固定 $B\ge4$ に対し $m\ge M\ge2$ で
$$
 |\rho_m(v)-\rho^\circ(v)|
 \le \varepsilon_B(M)+K_0\{\rho^\circ(v)-g_{B/2}(v)
                         +2^{-B/2}\rho^\circ(v)\},
 \qquad \varepsilon_B(M)\to0\quad(M\to\infty).
$$
ここで $K_0$ は $B,m,v$ によらない。実際、$\mathcal G_m(B)$ を通る分の質量は M234 より $g_B(v)$ に一様収束する。違反する単元終端の質量は M481 (1) の円柱公式と終端での共通下界から $(\rho^\circ(v)-g_B(v))/c_0$ 以下。非単元終端で最後のギャップが $B/2$ 以下の違反語は、最後の一手を除くと $B/2$ の制限に既に違反した単元終端の語となるから、その親の質量を足して3倍すればよい。最後のギャップが $B/2$ より大きい場合は全て足しても $\ll 2^{-B/2}\rho_{m-1}(v)\ll2^{-B/2}\rho^\circ(v)$。これで上の式を得る。上限を取って $w(v)$ を掛けて足し、(8) と $\sum w\rho^\circ=b_C$ から $l,M\to\infty$、次に $B\to\infty$ で結論を得る。

第二式は全類の和に対しても成立する。実際、絶対値の上限は $(1+3/c_0)\rho^\circ(v)$ 以下なので各類で $(1+3/c_0)b_C$ が上界となる。対照的に、$M\ge1$ 固定で $l\to-\infty$ なら (1) により第二式の左辺は $|P_C(l+M)-b_C|$ 以上で、下極限は $b_C$ 以上となる。

## What this result does not prove

(5) は $l\to+\infty$ の主張で、固定した $l$ の差を消さない。(2) で $j\to\infty$ としても $m=j+l$ では同じ未知の $P_C(l)$ が残る。三進一様分布での小さい誤差をこの固定幅の領域へ移す根拠は得られていない。逃走や非自明周期の排除、先行研究に対する優先性はいずれも未解決。
