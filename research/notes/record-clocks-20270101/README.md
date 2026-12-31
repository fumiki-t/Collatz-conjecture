# M693–723　短い期限での記録更新と、狭い帯での奇数終点数

2027-01-01。起点 [ecd16e2](https://github.com/fumiki-t/Collatz-conjecture/commit/ecd16e2b109fb9537b5e11733aaba2fbf58837d6)。一般証明案、独立数学監査前。H72 と H133 は OPEN。周期の複数行評価は明記した解析入力の下で CONDITIONAL。proves_collatz=false。

**一本の軌道での制約。** [M721–723](ONE_PATH_JA.md) は、以前の M6 の係数1の版を条件に、固定した帯 $[U,2U]$ で固定個の外れを許す最長の奇数遷移数が $(1+o(1))\log_3 U$ であることを導く。対数の変動が小さい長い軌道では、離れた窓の合計を制限できる。固定帯での下界構成は初等的である。

## 終点の個数と高速な逃走

**幅2の帯。** $n+1$ 個の相異なる奇数が、奇数写像 $y\mapsto(3y+1)/2^{v_2(3y+1)}$ で順につながるとする。帯 $[U,2U]$ は各列に一つ選べる。終点は帯内、外れは $d$ 個以下。連続した $2\cdot3^n$ 個の正整数の中に、こうした終点は何種類あるか。

* [M717](OCTAVE_JA.md) は初等的に最大個数の次数を求める。固定 $d$ なら $\Theta_d(n^{d+1})$。
* [M718–720](CONSTANT_JA.md) は対数の有理近似に関する既知の定理を追加し、任意の位置の区間に対して $d=0$ なら十分大きな $n$ でちょうど $n+1$、$1\le d=o(\sqrt n)$ なら
$$
     (1+o(1))(n+1)\frac{(r n\log_2(3/2))^d}{d!}
$$
  を得る。両側へ外れてよいとき $r=2$、全点が $U$ 以上なら $r=1$。より広い範囲の誤差は (34)。法27による局所的な区別と、最小の正の奇数代表を使える理由は別の補題になっている。

**高速な逃走。** 短縮写像 $T$ は偶数で半減、奇数で $(3x+1)/2$。$[2^m,2^{m+1})$ の全整数で、初めて自分を超える値が同じ整数となり、かつその時間が $L$ 以下である人の最大割合を $C_m(L)$ とする。
$\beta=2/(2-\log_2 3),\ b_0=1/\log_2(3/2)$。固定 $0<\rho<1/2$ で [M706](RECORD_JA.md) は次の二条件を結ぶ。

1. $L=(\beta+b_0)m-m^{1-\rho}$ としたとき、$C_m(L)=o(\mathcal R_m(m^{1-\rho}))$。分母は [M702 (18)](ROOT_JA.md) の明示式で、一般に正規分布の裾だけで代用できない。
2. 任意の固定正整数の最初の $j$ 手の偶数入力数が $j^\rho$ で割って無限大に行く。

片方を示す仕事が残る。$j^\rho$ を $\exp(300\sqrt{\ln j})$ に替える版もある。期限のほうも対応して変える。

## 証明の順序と依存関係

| 原稿 | 内容 |
|---|---|
| [M693–696](FINITE_JA.md) | 指定点への早着を重ね、有限時間の上昇を有限個の始点と期限で比較する。 |
| [M697–699](TILT_JA.md) | M233–235 から、総和の分布を傾けたときの三進合同つき局所極限へ進む。逆向きでは最後の最小点を使う。 |
| [M700–703](ROOT_JA.md) | 順向きでは最初の最大点を使う。この点に早く着く稀な集団で、出力分布を相対誤差つきで求める。1に行く割合の値は決めていない。 |
| [M704–706](RECORD_JA.md) | 厳密な初到達、期限に対する直接上界、固定した整数の偶数入力数の復元。 |
| [M707](MOVING_JA.md) | 始点を動かすときの二次的な遅れを対数減衰率から復元。 |
| [M708–710](CARRY_JA.md) | 周期で三項和の一致を許す高値の配置を絞る。大分母の検査は M248、M602、M635 に依存する。 |
| [M711–714](BAND_JA.md) | 外れの連続区間を数える。相異なる $L\ge U^{0.1978}$ 個の連続奇数点のうち $[U,2U]$ の外は十分大きい $U$ で 5.27% 超。周期の表の複数行評価は M627、M663 等に依存。 |
| [M715–717](OCTAVE_JA.md) | 対数の全変動が小さい帯、二次式の例、固定した幅2での上下界。 |
| [M718–720](CONSTANT_JA.md) | 幅2での先頭定数。有限の構成に実際の正整数が対応することの証明。 |
| [M721–723](ONE_PATH_JA.md) | 複数の窓の合計に対する M6 の適用、固定した帯での下界、長い軌道での出現頻度。 |

## 先行研究との比較

以下の L 番号は plasma-ai/collatz の公開稿をコミット 71b5307 に固定して読んだもの。査読や優先性は判定していない。

* [L14130](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index.md) は $2^{t/16}T^tx$ の最初の最小点と不変集合の密度を扱う。[L14147](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index.md) に中央域の厳密な初到達がある。[L15433 §§3–4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof.md) は最後の最小点を使う分解、傾いた法での局所評価を含む。M697–703 ではギャップの和から $9i/5$ を引き、(7) の近似不変な重み、(10a) の任意の負冪より遅く零へ行く傾斜、(20) の全出力の相対評価を調べた。切れ目の分布や傾斜の発想そのものに新規性を主張しない。
* [L348](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/div/L348_run_count_law_kernel/_index.md) は一つの固定帯の語数上界 $n+1$ を既に与えている。M718–720 の対象は、帯を選び直せる全軌道の終点の種類数で、外れも許す。使用した有理近似は [Lagarias, Lemma 2.2(1)](https://arxiv.org/pdf/math/0512006#page=10)。
* [L16079 §2](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_proof.md) と M711 の重み付けは共通する。L16102、L16121 との違いは [M716](OCTAVE_JA.md) を参照。[M654 が挙げた L13714(c1)](../occupancy-20261231/SWINGS654_JA.md) は M709 の範囲でより強い幅制限を掲げる。その巨大な検算は再実行していない。M708 の配置の議論をこの有限範囲の記録更新とは扱わない。

## 検算

リポジトリ直下で実行する。

~~~sh
python -m pytest -q tests/test_time693.py tests/test_clock697.py tests/test_moving707.py tests/test_carry708.py tests/test_lift709.py tests/test_band711.py tests/test_octave715.py tests/test_constant718.py tests/test_path721.py
sha256sum -c research/notes/record-clocks-20270101/SHA256SUMS
~~~

M709 で $2^{40}$ までの奇数の最小値候補を二通りで調べた。M717 の構成では910列、M719 の両側の構成では64,953列を検査した。いずれも有限例と証明に使う恒等式の検査で、極限や全範囲の証明認定は含まない。

## What this result does not prove

複数の軌道で達成できる個数と、実際の一軌道が達成する個数には隔たりがある。M721–723 の次の課題は、対数の変動が大きい軌道での制限と、M706 の正規化後の消失を直接示すこと。非反復軌道、非自明周期とも排除できていない。
