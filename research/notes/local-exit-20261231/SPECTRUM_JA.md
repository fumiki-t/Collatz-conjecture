# M552–M555　初上昇を選んだ後も残る時刻の偏り

2026-12-31。H72、OPEN、独立数学監査前。proves_collatz=false。[M548–M551](LOCAL_JA.md) の記号を使う。

## M552　選別の係数には消える周波数がない

$e(u)=\exp(2\pi\mathbf i u)$、長さ $\alpha$ の円で関数は一様確率、測度はそのまま積分して Fourier 係数を取る。$w$ は周期化して使う。$k\in\mathbb Z,\ \beta=1-2\pi\mathbf i k/\ln3$ と置くと
$$
 \widehat w(k)=\frac{1}{\beta}
  \mathbb E\left[((2/M)^\beta-1)\mathbf1_{M<2}\right]
 =\frac{2^\beta+(2/3)^\beta-2}{\beta}\mathbb E M^{-\beta}. \tag{1}
$$
一つ目は $0\le t<1-\log_2 M$ を積分する。二つ目は独立なコピー $M'$ と等確率の $A=1/2,3/2$ で $M$ が $\max(1,AM')$ と同分布だからである。実際
$$
 2\mathbb E M^{-\beta}
 =\mathbb E (\min(1,2/M))^\beta +(2/3)^\beta\mathbb E M^{-\beta}.
$$
$3^\beta=3$ なので分子の絶対値は $2/3$ 以上、$14/3$ 以下である。

$\tau=\inf\{i\ge1:C_i>1\},\ p=\Pr(\tau<\infty)$ とする。初手で半分になった後の到達確率は高々 $1/2$。非負マルチンゲール $C_i$ を有限時間との小さい方で止めてから極限を取ればよい。よって $p\le3/4$。到達後の増分の独立性だけで
$$
 \mathbb E M^{-\beta}
 =\frac{1-p}{1-\mathbb E[C_\tau^{-\beta};\tau<\infty]} .
$$
従って
$$
 \boxed{|\widehat w(k)|\asymp (1+|k|)^{-1},\qquad
  \widehat W_C(k)=\widehat w(k)\widehat\rho_C(-k).} \tag{2}
$$
これは $\widehat\rho_C(-k)$ 自身の非消滅を主張しない。$k=0$ では $\widehat w(0)=\eta$。選別後の関数から元の位相測度の全係数が決まり、回転対称性も両者で一致する。

## M553　逆算と変化率

$\kappa=\ln2$ とする。$\nu$ を $- \log_2 C_\tau$ に重み $C_\tau^{-1}\mathbf1_{\tau<\infty}$ を付けた分布、$\check\rho$ を反転測度とする。測度同士の畳み込みは質量の積で規格化する。関数 $F$ に
$$
 \mathcal D F=F\,du/\alpha-dF/(\alpha\kappa)
$$
を分布の意味で作用させる。$\widehat{\mathcal D F}(k)=\beta\widehat F(k)$ だから (1) は
$$
 \mathcal D W_C=
 \underbrace{\frac83(1-p)\,\delta_1*(\delta_0-\tfrac34\delta_{-1})
                *\sum_{j\ge0}\nu^{*j}}_{\Lambda}
                *\check\rho_C. \tag{3}
$$
実際 $\widehat\nu(k)=\mathbb E[C_\tau^{-\beta};\tau<\infty]$。$\|\nu\|\le p<1$ であり、$\Lambda$ の逆元は $\delta_{-1}$、$\sum_{j\ge0}(3/4)^j\delta_{-j}$、$\delta_0-\nu$ と定数の逆数の畳み込みである。従って微分を一度含めたデータからなら総変動ノルムで安定して復元できる。有限標本の差分から同じ精度が出るという主張はしていない。

ここから特異性を使う。[M406–M407](../late-targets-20261230/CLOCK_JA.md) の特異性の証明案を認めると、$\Lambda$ は可算個の点にしか質量を持たないので右辺は特異である。よって $W_C$ は連続かつ有界変動であり
$$
 W_C'(u)=\kappa W_C(u)\quad\text{Lebesgue ほとんど至る所}.
$$
平均 $\eta d(C)>0$ から定数ではあり得ない。この議論は異なる類の間の相互特異性を必要としない。

## M554　終点を足し合わせて時刻だけを見る

$P_Y(s)=\sum_z P_Y(s,z)$ とする。$\xi$ は固定実数。$k\in\mathbb Z$ について
$$
 \sum_s P_Y(s)e(-ks/\alpha)=
 \widehat w(k)\sum_C e(-k(L+D_C)/\alpha)\widehat\rho_C(-k)+o(1).
 \tag{4}
$$
一方 $\xi\notin\mathbb Z+\mathbb Z/\alpha$ なら $\sum_s P_Y(s)e(-\xi s)\to0$。特に任意の固定法で日付は漸近的に均等となる。

**証明。** (2) の表という場合は [M548 の式 (2)](LOCAL_JA.md) を指す。そこで各 $W_C$ を三角多項式で一様近似し、有限個の類を先に扱う。$\sum_s g_L(s-D_C)\to1$ で、非整数周波数 $\xi'$ では幾何級数と部分和変換から振動和は $O(1/(S_L|1-e(\xi')|))$。$\alpha$ は無理数なので一致周波数は高々一つ。残りの類は $\sum_Cd(C)<\infty$ で落とせる。

逃走があるとき、M553 と同じ特異性の入力で、ある有限の $J$ と $\delta>0$ があり、十分大きい全ての $Y$ で
$$
 \boxed{\max_{1\le k\le J}\left|\sum_s P_Y(s)e(-ks/\alpha)\right|\ge\delta.} \tag{5}
$$
もし否定すれば最初の $n$ 個が全て $1/n$ 以下の $Y_n\to\infty$ を取れる。可算個の類で $L+D_C\bmod\alpha$ がそれぞれ収束する部分列を対角的に取る。極限を $u_C$ とすると (2),(4) により $\sum_C\delta_{u_C}*\check\rho_C$ は全ての非零 Fourier 係数が0。三角多項式の稠密性から一様測度の定数倍である。しかしこれは正の質量を持つ特異測度であり矛盾。各類で勝手に位相をずらしても可算和は特異である。この定性的証明は $J$ を算出しない。[M570](ONE_JA.md) では別の入力で $J=3$ が得られる。

## M555　異なる二日を比べる

同じ入力の下、任意の固定 $a\in\mathbb Z\setminus\{0\}$ に対し逃走が一つでもあれば
$$
 \sum_s|P_Y(s+a)-P_Y(s)|\asymp_a1,\qquad
 \sup_s|P_Y(s+a)-P_Y(s)|\asymp_a L^{-1/2}. \tag{6}
$$
実際 (5) の周波数で差を取ると、$1\le k\le J$ について $|e(ka/\alpha)-1|$ の最小値が正。これで一つ目の下界が出る。M543 の有限個の時間窓とその $-a$ 平行移動を残せば、その外の差の和は下界の半分未満にできる。窓内は合計 $O_a(\sqrt L)$ 日であり二つ目も従う。上界は M543。逃走がなければそれぞれ $o(1),o(L^{-1/2})$。日付に関する累積正規近似だけからはこの下界は出ない。

終点も維持した場合には特異性を使わずに
$$
 \lim_Y\sum_{z,s}|P_Y(s+a,z)-P_Y(s,z)|
  =\sum_C\frac1\alpha\int_0^\alpha|W_C(u+a)-W_C(u)|\,du .
$$
固定平行移動で正規密度の差の絶対和が $o(1)$ となること、M554 の平均化を使えばよい。[M558](SHORT_JA.md) は各類の第一周波数が非零となる別の理由を与える。

## What this result does not prove

合算した日付で $J=1$ とはいえない。固定法での均等性を (5) に反するものと解釈できない。時間差を $Y$ とともに変化させたときの一様な漸近は示していない。
