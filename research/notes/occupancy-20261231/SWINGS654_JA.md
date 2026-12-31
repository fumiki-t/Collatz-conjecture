# M654–M660　短い上昇・下降の不足と、訪問先を平行移動できる評価

2026-12-31。H72、H133 は OPEN。M654 は文献比較。M655–M660 は独立監査前の証明案。proves_collatz=false。

[plasma-ai/collatz](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c) の公開研究ノートを固定して参照した。同ノートの「proved」という自己分類と、査読や独立再現の有無は区別する。以下では [L14351 §4–5](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof.md) の有限エントロピー評価を[補遺](ENTROPY655_JA.md)で再導出し、係数を $0.7915$ とした。その他の wiki の数値主張は比較用であり、証明には用いない。

短縮写像を $T(2z)=z,\ T(2z+1)=3z+2$、奇数列を $2^{v_i}y_{i+1}=3y_i+1$ とする。$\log$ は底2、$\alpha=\log3$。相異なる軌道区間とは、区間内の値が全て異なる正整数軌道をいう。

## M654　今回確認した重複と差

### 周期の奇数幅と割合

最小奇数を $m$、最大奇数を $M$、最小周期の奇数数を $p$、短縮手数を $S$、既約分母を $u=p/\gcd(S,p)$ とする。

* [L13714(c1)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index.md) は $2\le u\le 2^{16777216}$ の小分母の正の有理周期に対する検査を含む。特にこの範囲の正整数非自明周期に $M/m>3.83525$ を主張する。巨大な連分数検算は再実行していない。
* [L15485](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index.md) はこの有限検査と [L14700(a)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L14700_two_sided_log_bound/_index.md) の対数評価を用いて全期間で $M/m>3.11212$。[L15504](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index.md) は同じ有限検査と全 $y>0$ での $\sum_{p'\le y,\ p'\ {\rm prime}}\ln p'<(1+1/36260)y$ を入力に $M/m>3.14491$ を主張する。[L15926](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_index.md) は有限場所の部分空間定理と素数定理から十分長い周期に $M/m>3.1516$。いずれも数値は [M606](../threshold-20261231/ENTROPY_JA.md) の $3.0408$ を上回る。L15504 の [符号部分](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/code.md) と [対数部分](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/height.md) は別ファイル。これらの外部稿を再証明したわけではない。
* [L16191 §§1–3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16191_spread_from_eight_sums/_proof.md) の $3.98$ は**偶数を含む**最大最小比。これは $(3M+1)/(2m)$ である。同稿は $S/p$ を傾きに使って補正した奇数時刻の高さ $h_j$ に対して $\max h_j>1.409$ と $h_j\ge1$ が $p/18$ 個を超えることも主張する。実際の対数高さ変化とのずれの上界は $S-p\alpha$。同稿の八項和の一意性は $\max h_j+b\le3-S/p,\ b>0$ という狭い場合のもの。[M597–598](../threshold-20261231/CYCLE_JA.md) とは和を比較する点で重なる。
* [rStation 210 v1, Theorems 1–2](https://rstation.ai/problems/collatz/papers/210/v1) は周期の $2m$ 超の割合を $1/100$ より大きくし、漸近下極限を $127/2000$ 以上とする。有限軌道への版では奇数の相異性に加え、奇数数 $n$、総手数 $t$ に対し $3^n<2^t$、終点が始点以上という条件を置いている。
* [L15438](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index.md) は Wu–Wang による線形形式の下界を入力に、任意の連続 $u$ 奇数で $3.12704m$ を上回る個数が $u^{0.000003}$ を超えるとする。十分長い周期での主張で、正の一定割合は導けない。[L14196](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index.md) には同じ $u$ 個での割合があり、$2.68m$ 超で $0.0005$、$2.821m$ 超で $10^{-6}$ を超える。[L14495](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_index.md) は $m\le Y\le m^{1.00002}$ の区間 $[Y,2.821Y]$ 等へ拡張する。後二稿の周期版は $|a\ln2-q\ln3|\ge\max(|a|,|q|)^{-4.1263051}$ の十分大係数での下界と、指数和 $q^{-1}\sum_{j=0}^{q-1}e^{2\pi i t2^{j/q}}$ の $|t|\le q^k$ での $2h$ 乗積分が各 $\epsilon>0$ に対し $O_\epsilon(q^\epsilon)$ という $(k,h)=(3,6),(4,10)$ の二つの入力を使う。[L14196 §8](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof.md) に後者の導出がある。[L16051](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16051_occupation_of_disconnected_bands/_index.md) は別の条件で対数長合計 $1.49$ の非連結な区間の和集合まで扱う。高さの切り捨て条件にも注意を要する。
* 特に [M622](../threshold-20261231/SPREAD_JA.md) の $2.466m$ 超で $1/7000$ という行は、上記 L14196 の $2.68m$ の行を採用すれば十分長い周期では従う。$2.4m$ 超で $3/1000$ という行や、全ての期間に対する明示的な閾値まで同じ主張とはいえない。

### 相異なる軌道区間

* [L16102](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_index.md) は $N\le j\le2N$ で相異なる奇数点が $[c j^A,R c j^A]$ から外れる割合を扱う。$2\le R\le4$、$d=\log(R/2)$、$p_0=\alpha-1$、$F=d-(1-p_0)(d-p_0)_+$ とすると、$0<u<1/2$、$A(F+H_2(u)+2u)<\alpha$ で下極限 $u/(1+2u)$ を主張する。[同稿 §§1–3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_proof.md) と [M621](../threshold-20261231/SPREAD_JA.md) は終点の三進剰余、回転の二択、外れた連続位置の正整数分割で重なる。固定帯での漸近議論にも同じ方法が使える。L14495 は全点 $m$ 以上、長さ $m^{0.3131}$ 以上で相異なる場合にも上記の結論を与える。[L16121](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16121_short_windows_on_odd_paths/_index.md) の幅 $16/3$ では、部分空間定理を入力に、ある $0<Y\le V$ と幅 $[Y,16Y/3]$ の外が $L/4000$ 個以下の長さ $L=\lceil1.51\log_3 V\rceil$ の窓を $O(V^{0.497}\log V)$ 個に抑えている。
* [L13874](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L13874_several_moving_intervals/_index.md) は固定した逃走軌道上の**互いに離れた固定個の連続区間**を扱う。各区間では全ての短縮時点 $j$ が $[A\lambda^j,3A\lambda^j]$ にあり、$1/2\le\lambda\le3/2$ と $A$ を区間ごとに取る。部分空間定理を使い、先頭 $N$ 手での被覆率の上極限を $1-1/\alpha$ 以下とする。任意個の短い区間への適用は含まれない。
* [L15440](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index.md) は平行移動可能な区間への訪問数をある $s<0.905947$ で $O(X^s)$ とする。これを使えば長さ $N$ の相異なる正整数軌道区間の最高値は $\gg N^{1/s}$。[L16188](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_index.md) の指数 $0.94045$ より強い。依存する数値計算を含めて再現したという意味ではない。
* [L14032](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14032_confinement_and_short_swings/_index.md) は以下の M658 と同じ方向の短い上昇・下降を扱い、$3<R<4$ では指数の境界を $\delta=\log_3(R/3)$ とする。[L14350](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_index.md) は多項式高さの点が一定割合ある場合に両方向の変化を扱う。[L14351](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_index.md) は**固定した一つの** $[M,RM]$ での集中に $0.7936\delta$ を得ている。M655–658 ではこれを $0.7915\delta$ に変え、短い変化が乏しい訪問先を任意の整数区間で数える。符号の選択は L14032 と同じ。新規性は判定保留とする。

## M655　短い区間ごとに高さを選び直せる個数評価

$3<R'<4$、$\delta'=\log_3(R'/3)$、$0<\lambda<1/4$ を固定する。$m\to\infty$ を整数とし、$s_0=1000,\ n=17s_0,\ B=\lceil(1+\lambda)m/s_0\rceil,\ L=nB$ と置く。長さ $L$ 手の短縮軌道の族に次を仮定する。

1. 各始点は相異なり、始点集合の直径は $2^{m+o(m)}$ 以下。
2. 各軌道の全時点で値は $m^2$ 以上。
3. 各軌道で $L$ 手を $o(m)$ 個の連続区間に分割でき、各区間の両端を含めた最大最小比が $R'$ 以下。分割点も高さの範囲も軌道によって変えてよい。

ここで $o(m)$ の上界は族内で一様とする。このとき始点数は
$$
 \boxed{2^{(0.7915(1+\lambda)\delta'+o(1))m}\ \text{以下。}}             \tag{1}
$$
$2^{m+o(m)}$ は直径の上限であり、始点の絶対値には上限を設けない。

### 二択の場所の規則

[L14351 §§1–2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof.md) の符号化をこの設定で確認する。長さ $B$ の $n$ ブロックの境界でも区間を分ける。切れ目の総数は依然 $o(m)$。切れ目と、各切れ目での累積奇数手数 $J_t$ を記録する。前者は位置集合、後者は単調な整数列なので合計 $o(m)$ ビット。各小区間の最小値を $a$ とし、左端 $b$ の $\log_3(x_b/a)$ の近似値を記録する。小区間数の一様上限が $h=o(m)$ なら、幅 $2^{-\sqrt{m/h}}$ の区分にしても総費用は $o(m)$。絶対位置 $a$ は記録しない。

同じ記録を持つ群内では小区間ごとに
$$
 \log_3(x_t/a)=\log_3(x_b/a)+J_t-J_b-(t-b)\log_3 2+O(L/m^2)
 \in [0,1+\delta'].
$$
従って $J_t$ は高々二択であり、二択となり得るのは回転の位相が長さ $\delta'+o(1)$ の一定の弧内にあるときだけ。$\delta'<1-\log_3 2$ だから二択は隣り合わない。端点の $J_t$ は記録済み。各ブロックで二択の位置数 $d_i$ は $(\delta'+o(1))B$ 以下である。実際、無理数回転の区間計数は各固定 $\eta>0$ に対し長さ $r$ の部分で $(\delta'+\eta)r+O_\eta(1)$ 以下にできる。分母 $q$ の良い有理近似で $q$ 手ずつの一様格子と比較すればよく、$o(m)$ 個の誤差を足した後に $\eta\downarrow0$ とする。

二択の時点 $t$ の前後で奇偶の二手 $01,10$ が交換される。この交換をビットで記録する。ブロックの左端を $r$ とし、奇偶を $e_j$ とすると
$$
 x_r\equiv-\sum_{j=r}^{r+B-1}2^{j-r}3^{J_r-J_{j+1}}e_j\pmod {2^B}.
$$
従って交換の係数の2進付値は $t-1-r\le B-2$。係数ごとの付値の間隔は2以上。二つの記録のビット差は $-1,0,1$ のいずれかであり、異なる差同士の最初の不一致の係数は $\pm1,\pm2$。そこでの付値は後続の全てより真に小さく $B$ 未満である。よって剰余の差からビット差全体が分かる。

## M656　直径だけで足りる理由

$S_0$ を同じ記録群で実現されたビット列の集合とする。任意の $s_0$ ブロックへの射影は $S_0$ と $S_0-S_0$ のどちらでも各像の原像が $2^{o(m)}$ 個以下であり、同じビット列の始点の重複も $2^{o(m)}$ 以下になる。

[L14351 §3](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof.md) の部分空間定理の議論を記す。$A_t=3^{J_t}2^{-t}$ とすれば各小区間でその比が両方向とも有界だから $|\log A_t|=o(m)$。全ブロックの左端 $r$ では $A_r$ は群内共通である。
$$
 x_r/A_r=x_0+\sum_{j<r} e_j/(3A_j)=x_0+O(2^{o(m)}).
$$
選んだ $s_0$ ブロックで一致する二つの列を比べ、その対応する整数の差を $U_r$ とする。差の集合を比べるときは代表の二つの整数差の差とする。$X_r=U_r/A_r$ について
$$
 |X_r|\le2^{m+o(m)},\qquad |X_r-X_{r'}|\le2^{o(m)}                    \tag{2}
$$
が全ブロック左端で成り立つ。最初の不等式には始点の差だけを用いた。選んだ位置では $2^B\mid U_r$、従って
$$
 |X_r|_2\le2^{-r-B},\qquad |X_r|_3\le3^{J_r}=2^{r+o(m)}.
$$

選択位置の全てで $X_r\ne0$ となる反例列を仮定する。実場所で隣接差と最後の座標を、2進・3進では座標を取る。独立な形式の絶対値の積は $2^{m-s_0 B+o(m)}\le2^{-\lambda m+o(m)}$。全座標を $3^L$ 倍すれば積を変えずにノルム $2^{O(m)}$ 以下の整数ベクトルになる。よって [Bilu, Theorem 2.3](https://www.numdam.org/item/AST_2008__317__1_0.pdf#page=5) により部分列上で固定有理関係を得る。

消去の際は選択位置を順に連続群へ分け、最初は各一個とする。先頭 $r$、末尾 $t$ の群の代表を $X_t$ として
$$
 |X_t|_2\le2^{-t-B},\qquad |X_t|_3\le2^{r+o(m)}
$$
を保つ。固定関係の最後の非零係数の代表をそれ以前の代表で表す。その3進絶対値は直前の群の先頭を $r'$ として $2^{r'+o(m)}$ 以下となる。直前の群を統合する。$k$ 個の選択位置を持つ群の有限場所の積は $2^{-kB+o(m)}$ 以下、(2) も残る。次元を一つ減らして同じ手順を繰り返せる。一変数では分母を払った非零整数の積公式に反する。

以上から、選択位置のどこかで $X_r=0$。従って全ての左端で $|U_r|\le2^{o(m)}$。一つの基準の列を固定すれば、始点の候補は $2^{o(m)}$ 個以下。差の場合は全 $n$ 個の左端の整数差の候補の組が $2^{o(m)}$ 個以下なので、M655 の剰余から全ビット差が復元できる。これで射影の評価が出る。

ここで [L14351 §4 式 (7)、§5](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof.md) に基づく[補遺の式 (1)](ENTROPY655_JA.md) を使う。 $n=17000$ 個の二値ブロックを持つ集合 $S_0$ に対し、$S_0$ と $S_0-S_0$ の上記二種類の射影の重複がともに $P$ 以下であれば
$$
 \log |S_0|\le0.7915\,s_0\frac{\sum_i d_i}{n}+2\log P
$$
を得る。$P=2^{o(m)}$ として始点の重複と記録群を戻せば (1) が従う。

## M657　短い片方向の増加が乏しければ緩やかな部分がある

$3<R<R'<4$ とし、$k\to\infty$、$k\le m$ を整数とする。$km$ 手の短縮軌道を順方向または逆の時間順に読み、その順の値を $z_0,\ldots,z_{km}$ とする。後者も実在する一つの軌道を逆から読むだけである。時刻区間の重なりは両端を含めて判定する。

長さが $1$ 以上 $k^2$ 以下で $z_b>Rz_a$ となる $[a,b]$ を相異なる時刻だけ使って取れる最大個数が $m/k^3$ 未満とする。次が成立する。

1. 全ての部分区間で $\log(z_b/z_a)\le O(m/k+1)$。
2. さらに $\log(z_{km}/z_0)\ge -m-o(m)$ なら、長さ $L$ 手の部分区間があり、これを $o(m)$ 個の最大最小比 $R'$ 以下の区間に分けられる。ここで $L$ は M655 のもの。隣接する小区間は境界点を共有してよい。

**証明。** 極大な互いに交わらない増加区間を一組取る。その内部と両側の隣接辺を一手ずつに切り分ける。手数は合計 $(k^2+2)m/k^3$ 以下。残る連続した辺は $k^2$ 手ずつとその余りに分割する。これらの部分は合わせて $O(m/k+1)$ 個で、内部ではどの二点も時間順に $R$ 倍を超えては増えない。単独の一手もどちらの向きで読んでも増加倍率が高々2なので、全ての部分にこの性質がある。任意の部分区間をこの切れ目で分ければ第1項を得る。

各部分内を先頭から走査し、最大最小比が初めて $R'$ を超えた時点で切る。超過点は直前までの最大値の $1/R'$ 未満となるしかない。その最大値は走査先頭の $R$ 倍以下なので、超過点は先頭の $R/R'$ 倍未満。超過点の直前までを一区間とし、超過する一辺だけを別の一区間としてから、超過点から再開する。一辺の比はどちら向きでも高々2である。各超過ごとに $\log(R'/R)>0$ 以上の純減があり、最後の余りの純増は各部分で高々 $\log R$。全体での超過回数は
$$
 \le \big(m+o(m)+O(m/k+1)\log R\big)/\log(R'/R)=O(m).
$$
全体を長さ $L$ ごとに読み、最後の余りは捨てる。$L/m$ が有界なので完全な区間は $\gg k$ 個あり、どれか一つの内部の切れ目は $O(m/k)=o(m)$ 個で済む。

## M658　任意の平行移動区間から見た短い変化

$3<R<4$ および
$$
           0.7915\log_3(R/3)<s<1
$$
を固定する。ある正整数 $D,Q$ と $c>0$ が存在する。任意の $X\ge2$ 個の連続正整数からなる区間 $I$ と、任意の相異なる有限短縮軌道について $m=\lceil\log X\rceil$ とする。$I$ を訪問した時点のうち $O_{R,s}(X^s)$ 個を除き、次の二つをともに満たす。

* 後続 $Dm$ 手内で、長さ $1$ 以上 $Q$ 以下の互いに交わらない上昇区間 $x_b>R x_a$ が $cm$ 個以上ある。
* 先行 $Dm$ 手内で、同じ長さ条件の互いに交わらない下降区間 $x_a>R x_b$ が $cm$ 個以上ある。

前後の端で所定の手数を取れない時点は例外に含める。$I$ の左端、大きな変化の起きる位置、軌道長に上限を設けない。

### 証明

各方向で別々に定数を得ればよい。$R'>R$ と $\lambda>0$ を M655 の範囲で十分近く、小さく取り
$$
          a'=0.7915(1+\lambda)\log_3(R'/3)<s
$$
とする。ある方向で成り立たないと仮定する。$D=k,\ Q=k^2,\ c=k^{-3}$ として各 $k$ で $m\ge k$ を十分大きく選び、失敗する時点が $X^s$ を超える例を取れる。有界な $X$ では訪問数が $X$ 以下なので、必要なら仮定の定数を大きくできる。

端の不足と、対象の $km$ 手のどこかで値が $m^2$ 未満になる時点は除いてよい。相異性により除く個数が $O((km+1)m^2)$ だからである。残る各訪問から指定方向へ $z_0,\ldots,z_{km}$ と読む。倍率 $a_t$ を、順向きの一手なら $3^{e}/2$、逆向きなら $2/3^{e}$ とし、$e$ は元の順方向の出発点の奇偶とする。$A_0=1,\ A_t=\prod_{j<t}a_j$ と置く。

各一手は $z_{j+1}=a_j z_j+b_j$、$|b_j|\le1$。どちらの向きでも対数の補正の合計絶対値は $O(km/m^2)=O(1)$。M657 の第1項から任意の連続部分の倍率積は $2^{o(m)}$ 以下なので、全 $t$ で一様に
$$
             z_t=A_t z_0+O(2^{o(m)}).                         \tag{3}
$$
補正項が高々 $km\le m^2$ 個であり、それぞれに後続の倍率積を掛ければよい。

ある $t$ で $A_t\le2^{-m}$ なら、その $t$ と奇数手数で分ける。この二つを指定すると $A_t$ 自身が固定される。同じ組では $z_0$ の直径が $X$ 以下だから、(3) により $z_t$ の直径が $2^{o(m)}$ 以下。時差が固定されているため $z_t$ は全て相異なる。組数は $(km+1)^2$ 以下。よってこの場合の総数も $2^{o(m)}$ 以下である。

残る場合、$A_{km}>2^{-m}$ と対数補正から M657 の第2項が使える。得られた長さ $L$ 手の部分を常に**元の順方向**で見た左端で分類する。分類に使うのは元の訪問時点との時差 $t$ とその間の奇数手数だけである。逆向きで探索したときは、探索順で後の端が左端となる。分類数は再び多項式。各群で左端は全て相異なり、(3) と $A_t\le2^{o(m)}$ から左端集合の直径は $2^{m+o(m)}$ 以下。高さの下限と分割条件もあるため (1) が使える。全失敗数は
$$
                  \le 2^{(a'+o(1))m}<X^s
$$
となり矛盾する。

## M659　奇数だけで測った短い上昇

$2<A<8/3$、$0.7915\log_3(A/2)<s<1$ を固定する。$I$ は M658 と同じ。相異なる連続した奇数列での $I$ への訪問のうち $O_{A,s}(X^s)$ 個を除き、その後の $Dm$ **奇数手**の中に
$$
         1\le j-i\le Q,\qquad y_j>A y_i
$$
を満たす互いに交わらない区間が $cm$ 個以上ある。$D,Q,c$ は $A,s$ に応じて選ぶ。

実際、$3A/2<R<4$ を十分近く取り M658 を使う。末尾の $Dm$ 奇数は例外に含めてよい。最初と最後の奇数を結ぶ短縮軌道に重複はない。偶数が二回現れれば次の奇数も二回現れるためである。短縮軌道での上昇区間 $[a,b]$ に含まれる最初の奇数を $y_i$、$b$ より真に前の最後の奇数を $y_j$ とする。上昇があるので $a$ 以上 $b$ 未満の位置に奇数がある。$y_i\le x_a$、$x_b\le(3y_j+1)/2$ より
$$
              y_j>(2R/3)y_i-1/3.
$$
$y_i>1/(2R-3A)$ なら $y_j>A y_i$、特に $j>i$。小さい $y_i$ は相異性から各窓で有界個しかなく、$c$ を半分にできるほど大きい $X$ で結論が従う。残りの $X$ は例外数の定数で吸収できる。下降側にはこの移し替えを主張しない。一回の長い偶数列だけで短縮写像の下降区間を多数含み得る。

## M660　長い区間と無限軌道への帰結

(1) M659 の定数で、$L_0$ 個の相異なる連続奇数で $[U,AU]$ の外に出た個数を $E$ とすると、$U\ge2$ で
$$
                 L_0 \ll_{A,s} U^s+E .                          \tag{4}
$$
実際、帯を含む長さ $X\asymp_A U$ の整数区間で M659 を使う。帯内の合格した各訪問は、以後 $Dm$ 手以内に異なる外れ値を少なくとも $cm$ 個必要とする。二つの端点がともに帯内なら $y_j>A y_i$ は不可能なためである。一つの外れ値は高々 $Dm+1$ 回しか使われない。これを二重計数すればよい。

例えば $R=3.9287$ と $s=0.19435$ では
$$
  0.7915\log_3(R/3)<s<1/5.145,\qquad 3(2.619)/2<R.
$$
従って十分大きな $U$ で $L_0\ge U^{1/5.145}$ なら $[U,2.619U]$ の外が一定割合必要である。[M621](../threshold-20261231/SPREAD_JA.md) のような発効点と割合の具体値は得ていない。

(4) 単独について、$s>0.7936\log_3(A/2)$ とした旧係数の版は [L14351](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_index.md) からも従う。最初と最後の帯内の奇数で区切り、間に外れ値がない隣接帯内奇数の間は短縮軌道全体が $[U,RU]$ にある。$b\ge1$ 個の外れ値を挟むときは、各 $3+1/y_i\le4$ を掛けて両端の比を用いれば、短縮手数は $2(b+1)+\log A\le6b$ 以下。従って短縮軌道の外れ値数は $O(E)$。L14351 で誤差をゼロにし、指数に十分小さい余裕を足せばよい。M658–659 では帯を一度訪れてすぐ去る点も個別に数えられる。

(2) 固定した非周期軌道の奇数列で $y_i\le C(1+i)^{5.145}$ と仮定する。最初の $N$ 奇数のうち $O_C(N^{5.145\cdot0.19435})=o(N)$ 個を除き、次の $O(\log N)$ 奇数手以内に倍率 $2.619$ を超える長さ有界の上昇が互いに交わらず $\gg\log N$ 個ある。これは $I=[1,\lceil C(1+N)^{5.145}\rceil]$ として M659 を適用すればよい。無限軌道でも必要な長さだけ有限区間を延ばして適用できる。全時点での多項式上界を仮定しない場合も、この $I$ を訪れる奇数時点について同じ例外数の評価が残る。

## What this result does not prove

短い上昇と下降が頻繁でも、上昇が後の下降を上回る可能性は残る。多項式上界の仮定を全逃走軌道に対して示したわけでもない。非周期逃走の排除、非自明な正整数周期の排除、文献上の優先性の確定はいずれも未達である。
