# M221　三進シラクサ分布の全実数次数と固定総和の像数

2026-12-30。OPEN、独立監査前。proves_collatz=false。[M197](CYLINDERS_JA.md) の正次数と [M220](THRESHOLD_JA.md) の最小質量・負次数を使う。ここで新たに計算する範囲は $0<q<1$。対数とエントロピーは自然対数で扱う。

$0<\theta<1$、$b=1-\theta$。長さ $n$ の正整数列 $g=(e_1,\ldots,e_n)$ をギャップ語とし、
$$
 S_j=\sum_{i=1}^j e_i,\quad
 P_\theta(g)=\theta^n b^{S_n-n},\quad
 Y(g)=\sum_{j=1}^n3^{j-1}2^{-S_j}\pmod{3^n},\quad
 \mu_{\theta,n}(y)=\sum_{g:Y(g)=y}P_\theta(g).
$$
$Y$ は単元に値を取る。各単元の質量は正である。以下、零・負次数を含め、和は法 $3^n$ の単元だけにわたる。
$$
 \Phi_\theta(q)=\lim_{n\to\infty}\frac1n\ln\sum_{3\nmid y}\mu_{\theta,n}(y)^q,\qquad
 W_{\theta,q}=\frac{\theta^q}{1-b^q}\quad(q>0).
$$
$f(u)=u\ln u-(u-1)\ln(u-1)$（$u\ge1$、$0\ln0=0$）、$f(u_*)=\ln3$、$p_*=1/u_*$ とする。

## 結論

全ての固定した実数 $q$ で極限が存在する。$0<\theta\le p_*$ では
$$
 \boxed{\Phi_\theta(q)=
 \begin{cases}
 (1-q)\ln3 & q\le1,\\
 \max\{(1-q)\ln3,\ \ln W_{\theta,q}\} & q>1 .
 \end{cases}}
$$
$p_*<\theta<1$ では
$$
 q_c=\frac{\ln(1-p_*)}{\ln b}\in(0,1),\qquad
 a_\theta=\ln\theta+(u_*-1)\ln b,
$$
$$
 \boxed{\Phi_\theta(q)=
 \begin{cases}
 \ln3+q a_\theta & q\le q_c,\\
 \ln W_{\theta,q} & q\ge q_c .
 \end{cases}}
$$
各場合で $q=0$ は単元の総数 $2\cdot3^{n-1}$、$q=1$ は質量和 1 に対応する。$q<0$ は [M220](THRESHOLD_JA.md) の式である。

### 1. 語から像に移るときの情報損失

パラメータを $0<\psi<1$ とし、$G$ を $P_\psi$ で抽出したギャップ語とする。$Y=Y(G)$ と書く。直接計算すると
$$
 \frac{H_\psi(G)}n=-\ln\psi-\frac{1-\psi}{\psi}\ln(1-\psi)=f(1/\psi).
$$
$H_\psi(Y)\le\min(H_\psi(G),n\ln3)$。下界は任意の $s>1$ で Jensen により
$$
 H_\psi(Y)\ge-\frac1{s-1}\ln\sum_y\mu_{\psi,n}(y)^s.
$$
[M197](CYLINDERS_JA.md) を適用し、$n\to\infty$ の後に $s\downarrow1$ とする。
$$
 \left.\frac{d}{ds}\ln W_{\psi,s}\right|_{s=1}
 =\ln\psi+\frac{1-\psi}{\psi}\ln(1-\psi)=-f(1/\psi)
$$
なので上下界が一致し、
$$
 \lim_n\frac{H_\psi(Y)}n=\min\{f(1/\psi),\ln3\},\qquad
 \lim_n\frac{H_\psi(G\mid Y)}n=\max\{f(1/\psi)-\ln3,0\}. \tag{A}
$$
$G$ のエントロピーは有限で、$Y$ はその関数である。従って条件付きエントロピーは両者の差でよい。$f$ は増加するから $\psi\ge p_*$ の場合、境界を含め情報損失は $o(n)$ である。

### 2. $0<q<1$ の傾斜

$\psi=1-b^q$ と取ると、語ごとに
$$
 P_\theta(g)^q=W_{\theta,q}^{\,n} P_\psi(g).
$$
非負数の和の $q$ 乗は各 $q$ 乗の和以下なので、像での $q$ 乗和は $W_{\theta,q}^{\,n}$ 以下。逆に、像ごとに最大の一語だけを残すと
$$
 \sum_y\mu_{\theta,n}(y)^q
 \ge W_{\theta,q}^{\,n}\sum_y\max_{g:Y(g)=y}P_\psi(g).
$$
右辺の和は、$Y$ を知って最も確からしい $G$ を一つ選ぶ成功確率である。各条件付き分布で最大確率はエントロピーの負の指数以上。従って Jensen により
$$
 \sum_y\max_{g:Y(g)=y}P_\psi(g)
 \ge \mathbb E_\psi\exp\{-H_\psi(G\mid Y=y)\}\ge\exp\{-H_\psi(G\mid Y)\},
$$
ここで最初の期待値は $y$ を $\mu_{\psi,n}$ で平均したもの。$\psi\ge p_*$ なら (A) により $\exp(-o(n))$ 以上であり、$\Phi_\theta(q)=\ln W_{\theta,q}$ となる。$\theta>p_*$ での条件 $\psi\ge p_*$ は $q\ge q_c$ と同値。

### 3. 残る区間

$\theta>p_*$ で $b^{q_c}=1-p_*$ と $f(u_*)=\ln3$ を使うと
$$
 \ln W_{\theta,q_c}=q_c\ln\theta-\ln p_*
 =\ln3+q_c a_\theta .
$$
各 $n$ で対数を取った質量の $q$ 乗和は、Hölder により $q$ の凸関数。$0<q<q_c$ では 0 と $q_c$ を結ぶ直線が上極限の上界になる。$\theta\le p_*$ の $0<q<1$ では 0 と 1 を用いる。いずれの下界にも
$$
 \sum_y\mu_{\theta,n}(y)^q\ge 2\cdot3^{n-1}\left(\min_{3\nmid y}\mu_{\theta,n}(y)\right)^q
$$
と [M220 の (27)](THRESHOLD_JA.md) を適用すれば同じ直線が得られる。

$q>1$ は M197 そのものである。$\theta>p_*$ のときは $\ln W_{\theta,q}$ が $q$ の凸関数で、1 での接線の傾き $-f(1/\theta)$ が $-\ln3$ より大きいため、常に $\ln W_{\theta,q}$ の側が選ばれる。以上で全ての次数を覆った。

## 系　総和を厳密に固定した語の像と多重度

こちらには M197 だけで足りる。整数 $t=t(n)\ge n$、$t/n\to u$、$1\le u<\infty$ とし、
$$
 C_{n,t}(y)=\#\{g:S_n=t,\ Y(g)=y\},\qquad
 M_{n,t}=\#\{y:C_{n,t}(y)>0\}
$$
とする。$d=\min(f(u),\ln3)$、$r=f(u)-d$ とおけば
$$
 \boxed{\lim_n\frac1n\ln M_{n,t}=d.}
$$
さらに $S_n=t$ の全語から一様に $G$ を選ぶと、任意の固定 $\varepsilon>0$ について十分大きな $n$ で
$$
 \boxed{\Pr\left(\left|\frac1n\ln C_{n,t}(Y(G))-r\right|>\varepsilon\right)
 \le e^{-c_\varepsilon n}}
$$
となる。定数は $u,\varepsilon$ に依存してよい。$u=u_*$ も含む。

実際、全語数は $N_{n,t}=\binom{t-1}{n-1}=\exp(nf(u)+o(n))$。$u=1$ ではこの評価だけで両結論を得る。以下 $u>1$ とする。像数は $\min(N_{n,t},3^n)$ 以下なので、$C_{n,t}(y)<\exp(n(r-\varepsilon))$ の像に属する語の割合は $\exp(-\varepsilon n+o(n))$ 以下である。

逆向きには $\psi=1/u$ とする。$S_n=t$ の各語は $P_\psi$ のもとで共通質量 $\psi^n(1-\psi)^{t-n}=\exp(-nf(u)+o(n))$ を持つ。よって $\Pr_\psi(S_n=t)=\exp(-o(n))$ で、条件付き分布は上の一様分布になる。$C_{n,t}(y)>\exp(n(r+\varepsilon))$ なら
$$
 \mu_{\psi,n}(y)\ge\exp(n(-d+\varepsilon/2))
$$
が十分大きな $n$ で成立する。このような像の $\mu_{\psi,n}$ による総質量は任意の $s>1$ で
$$
 \le \exp(n(s-1)(d-\varepsilon/2))\sum_y\mu_{\psi,n}(y)^s.
$$
(A) に用いた M197 の右辺は $s\downarrow1$ で $-(s-1)d+o(s-1)$。よって 1 に十分近い $s>1$ を固定すれば上の総質量は指数的に小さい。これを $\Pr_\psi(S_n=t)$ で割っても指数的に小さく、所望の両側評価が得られる。

最後に $C_{n,t}(y)\le\exp(n(r+\varepsilon))$ の像に全語数の $1-o(1)$ が入る。従って像数の対数を $n$ で割った下極限は $f(u)-r-\varepsilon=d-\varepsilon$ 以上。$\varepsilon\downarrow0$ で一致する。

## What this result does not prove

語を一様に選んで見る多重度と、単元を一様に選んで見る多重度は別の分布である。特に $u=u_*$ で像数の対数指数が $\ln3$ に達しても、全単元を覆うことや一定割合を覆うことは従わない。固定した正整数の軌道が、平均による評価で例外となる剰余を通り続ける可能性も残る。
