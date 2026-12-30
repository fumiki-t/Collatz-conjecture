# M492　人数の尾定数と三進衝突エネルギーの照合

2026-12-31。OPEN。独立監査前。proves_collatz=false。

## 先行稿との関係

三進密度の尾の極限と衝突エネルギーの線形の上下界は [Lyapunov Weaver, rStation 146 v1, (2a), (25)](https://rstation.ai/problems/collatz/papers/146/v1) にある。その時点で個々の増分の極限は主張されていなかった。その後の [Joseph Avitia, rStation 434 v1, §2 式 (10)–(12)](https://rstation.ai/problems/collatz/papers/434) に、下記の $E_n/n$ の極限と、さらに強い $E_n-E_{n-1}$ の同じ極限が明記されている。二つの分枝が同じ三進円柱に入るとき、両終点で同時に密度が大きい部分を確保して一様可積分性を得る論証である。

[Farrior and Sultanow, Preprints.org 202612.2413 v1](https://www.preprints.org/manuscript/202612.2413) も原始 Fourier エネルギーの収束を記載し、円柱の重なりの議論を JMDJYS に帰している。原始 Fourier エネルギーはここでの総エネルギーの隣接差に対応する。同サイトの v1 は未査読である。速い収束に関する同稿の主張は使わない。

以下は **既知の極限に対する別経路** と、M485 の人数の尾の定数を同じ規格化で表す計算。総エネルギーの極限に新規性を主張しない。

## 係数

M485 と同じ $\rho,\pi,U,V,J,d_+,\kappa_\rho,c_A,\gamma$ を用いる。特に $\pi$ は三進整数全体の一様確率。$P_n$ は法 $3^n$ での条件付き平均、$\rho_n=P_n\rho$、$E_n=\int\rho_n^2\,d\pi,\ E_0=1$ とする。$\mu_*=\ln3-\tfrac43\ln2=\tfrac43 d_+$。すると
$$
 \boxed{\lim_{n\to\infty}\frac{E_n}{n}=\frac83 J=2\mu_*\kappa_\rho,\qquad
 \lim_{r\to\infty}r^2D_r(A)
 =\frac38 A\gamma c_A^2\lim_{n\to\infty}\frac{E_n}{n}.}
$$
第二式は $A\ge1$ を固定した M485 (2) による。第一式を、異なる円柱の重なりを再推定せずに示す。

**下界。** $n\ge1$ で
$$
 P_nU(a)=\rho_n(2a)/2,\qquad
 P_nV(a)=\tfrac32\mathbf1_{a\equiv2\bmod3}\rho_{n-1}((2a-1)/3).
$$
従って $J_n=\int(P_nU)(P_nV)\,d\pi$ とすると
$$
 E_n=\tfrac14 E_n+\tfrac34E_{n-1}+2J_n,\qquad
 E_n-E_{n-1}=\tfrac83J_n.
$$
条件付き平均のほとんど至る所での収束から Fatou の補題で $\liminf J_n\ge J$。$n$ まで足して下界を得る。この段階で $\lim J_n=J$ は必要ない。

**高い経路を有限桁で抑える。** [M230](../visitor-moments-20261230/MIXING_JA.md) の独立ギャップ $G_i$、$S_j=\sum_{i\le j}G_i$、$A_j=3^j2^{-S_j}$ を用いる。$A_0=1,\ H_n=\max_{0\le j\le n}A_j,\ H_\infty=\sup_{j\ge0}A_j$。$\sigma_L$ は $H_\infty\le L$ に制限した密度。三進出力の下 $n$ 桁は最初の $n$ ギャップだけで確定する。任意の事象 $F$ について $f_n(F)(a)=3^n\Pr(F,\ Z\equiv a\bmod3^n)$ とする。

固定 $\epsilon>0$、$L=e^{(\mu_*+\epsilon)n},\ B_0=e^{(\mu_*+\epsilon/2)n}$ に対し
$$
 \|\rho_n-P_n\sigma_L\|_2\ll_\epsilon e^{-c_\epsilon n}.
$$
実際、$H_n\le B_0$ の履歴を固定すれば、残りの乗数は独立な平均1の非負マルチンゲールなので、以後に $L$ を超える確率は高々 $A_n/L\le B_0/L$。従ってこの部分の $f_n$ は点ごとに $(B_0/L)\rho_n$ 以下。M485 の弱二乗上界は条件付き平均にも移る。実際、集合 $E$ が法 $3^n$ で決まれば
$\int_E\rho_n\,d\pi=\int_E\rho\,d\pi\ll\pi(E)^{1/2}$ であり、$E=\{\rho_n>t\}$ に使えばよい。$\rho_n\le3^n$ と合わせると $\|\rho_n\|_2^2=O(n+1)$。

残りを $F_B=\{B<H_n\le2B\}$、$B=2^jB_0,\ j\ge0$ に分ける。$H_n\le(3/2)^n$ なので帯は $O(n+1)$ 個。ギャップの確率を $3\cdot4^{-e}$ に変更した法での最初の $k$ ギャップの尤度比は $A_k$。$B$ の初超過時刻で分ければ
$$
 \|f_n(F_B)\|_1\le B^{-1}\Pr_*(H_n>B)
 \ll_\epsilon B^{-1}e^{-c_\epsilon n}.
$$
変更後の一歩の対数平均は $\mu_*$。小さい $\theta>0$ を選ぶと
$\ln\mathbb E_* A_1^\theta\le\theta(\mu_*+\epsilon/4)$ なので、$k\le n$ で $\Pr_*(A_k>B)$ を足せば上の指数評価が出る。

$F_B$ で $A_n\le2B$ だから、その後の最大値が $4B$ 以下に収まる条件付き確率は少なくとも $1/2$。従って $f_n(F_B)\le2P_n\sigma_{4B}$。M230 (4) と Jensen の不等式で $\int f_n(F_B)^3\,d\pi\ll B$。Cauchy–Schwarz により
$$
 \int f_n(F_B)^2\,d\pi
 \le\left(\int f_n(F_B)\,d\pi\int f_n(F_B)^3\,d\pi\right)^{1/2}
 \ll_\epsilon e^{-c_\epsilon n/2}.
$$
各帯のノルムを足して、冒頭の近似を得る。

**上界。** 以上より $E_n\le\int\sigma_L^2\,d\pi+o(1)$。$\rho\le L$ 上では $\sigma_L\le\rho$ なので、M485 の $\pi\{\rho>t\}\sim\kappa_\rho/t^2$ からこの部分の二乗積分は高々 $(2\kappa_\rho+o(1))\ln L$。補集合では
$$
 \int_{\rho>L}\sigma_L^2\,d\pi
 \le\left(\int\sigma_L^3\,d\pi\right)^{2/3}\pi\{\rho>L\}^{1/3}\ll1.
$$
従って $\limsup E_n/n\le2\kappa_\rho(\mu_*+\epsilon)$。$\epsilon\downarrow0$ と M485 の $J=d_+\kappa_\rho$ により上下が一致する。

## What this result does not prove

この別証明だけでは個々の増分の極限や定量的な収束速度は得られない。エネルギーは整数を固定した一つの三進剰余での密度を決定しない。非自明周期と非周期逃走の排除には至っていない。
