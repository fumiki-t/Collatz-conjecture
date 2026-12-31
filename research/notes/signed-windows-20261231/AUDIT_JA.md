# 前回の監査の反映と先行研究についての訂正

2026-12-31。対象は [571e664](https://github.com/fumiki-t/Collatz-conjecture/tree/571e6644bd6e44b112083c0cb0c438350212cf30/research/notes/transport-profile-20261231)。ユーザー提供の独立数学監査報告の SHA-256 は ad125580172c0b5d1fb5159b6aca9d0ea38574cb006b2cfbff4ed942709fc083。A・B・C の主要主張を支持し、重大な欠落なしとの判定だった。M241 の詳細全体は監査対象外。報告の有限検算と今回の検算は別であり、今回の新しい命題は同監査を受けていない。全件 OPEN。proves_collatz=false。

## 三つの補足

1. [M518 (2)](../transport-profile-20261231/SPLIT_JA.md) の交換子は必要。$s=4,n=1,X=3$ で元の始点は1だけ、$q_4(1)=2$ なので値は0。終点だけで切ると $5\mapsto1$ のギャップ4が $2/5$ を与える（1自身は $QH$ の項と打ち消す）。$5$ は外から内なので補正 $-2/5$。ギャップ4以下で終点1に来る他の親は1だけ。[有限例](../../../tests/test_min521.py) を追加した。
2. **逃走境界の補題。** 逃走類 $C$ を固定し、正の固定倍率区間 $[aX,bX)$ 中の固定した法 $2^k3^l$ の奇数剰余で $C$ に属する始点から一様に選ぶ。$\log_2 X=\lambda n+O(1),\ 0<\lambda<\mu$ なら任意の固定整数 $h$ に対し $U^{n-h}x\to\infty$ が確率収束で成立する。実際、固定逃走列上の $y_j$ への到達集合は [M263 (4)](../ordinary-traces-20261230/MOVING_JA.md) で $d(F_{y_j})\uparrow d(C)>0$。[M257](../ordinary-traces-20261230/LANDING_JA.md) でこの固定剰余でも $j$ を先に大きく固定して大部分を覆える。M238・M240 と M257 による両側評価で到達奇数手数は $\lambda n/\mu+O_{\Pr}(\sqrt n)$。残りは確率的に無限大へ行く。以後は固定列なので速度の仮定は不要である。
3. **密度なしの経路。** [M233](../ordinary-traces-20261230/JOINT_JA.md) から M498–M500 の総和可能な分解を使う。M235 の中央の総和を足して $h_j(v)\gg 1/v$ を単元で得る。これと M509 で M502 の各 $w_C$ の正値、M503–506 の端点を処理する。[M507](../transport-profile-20261231/SLICE_JA.md) の判定は $\lim B(9m,5m)=\sum_{C\ne C_1}w_C$ だけで成立する。$w_C=\kappa d(C)$ の同定および M518–520 の分離には別の入力が要る。

## 訂正　同じ数値の先行判定がある

前回の [比較表](../transport-profile-20261231/PRIOR_JA.md) は plasma-ai の論文本体を中心に照合し、同リポジトリの研究 Wiki の下記の直接の先例を見落とした。リンクはすべて同じ固定コミット。Wiki 内の証明済み表示は当リポジトリでの認証や査読誌への掲載を意味しない。

* [L13783、12月12日](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index.md#L10-L36) は $D(5m-1,9m)$ が M502–508 の中心式 $B(9m,5m)$ と同じで、係数、0極限による判定、傾きごとの分離にも直接の先例がある。奇数に関する密度と全体の密度は、2倍で不変な集合で一致する。端の許容範囲や補題の全てが同一だとは言わない。
* [L15526、12月26日、式 (1)–(2)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index.md#L88-L109) で全始点の上側の符号和を $S(s,n,X)$ とする。偶数始点を除くと
$$
 S(s,n,X)-\tfrac12 S(s-1,n,X/2)
$$
である。端点の $2^s$ は $n>0$ では無関係。$s=9m,n=5m,X=D=2^s3^{-n}$ では両項の $S$ とも $2\kappa d_{\rm esc}$ に近づく。よって差は $\kappa d_{\rm esc}$。L13783 から引けば M520 の小さい側の式も出る。
* 一般の切断でも $Y=\log_2 X,\ \gamma=P/q$ と書くと同稿の $\beta_C=\alpha(2-\gamma)/(2(\gamma-\alpha))$。従って正規分布の引数は
$$
 t-\beta_C u=\frac{(2-\gamma)Y-\mu(s-\gamma n)}
 {(\gamma-\alpha)\sqrt{2Y/\mu}}.
$$
上側から下側へ移すと M519 (5) の引数と一致する。$s-1,X/2$ への移動は各固定周期で極限を変えない。$X=D$ の固定倍率で $D$ を超える側は同稿 (2) の直接の範囲外だが、(1) を $X=D$ として固定倍率区間上の $J_s=n$ の人数は $J_s<n+1$ と $J_s<n$ の差から $o(D)$。従って同じ極限である。以上の理由で前回の中心式と分離を新規成果として扱わない。

## 今回の比較範囲

- [L14199](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index.md#L35-L44) は初到達前の通常最小値を保持し、経過手数と奇数回数で一様化する。単集合で時刻と奇数回数を $(2r,r)$ に取り、偶数始点の半分の重みを引けば M521 の固定最小値と近い。[L13800](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index.md) は $\sqrt{n\ln n}\ll h=o(n)$ で記録条件と逆数を使い、[L15874](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_index.md) は厳密な奇数記録に相当する条件で個別の終点を扱う。[L14362](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index.md) には速度の存在と分布の収束の同値性もある。M529–530 は最小値までの均衡条件と線形の記録水準を組み合わせ、速度を直接の原子として取り出す。
- [L15643](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index.md) は移動する標的の一つの奇数回数で逃走を検出し、[同証明](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof.md#L212-L260) に周期点係数の先例がある。M531–534 は区間を切り、線形範囲で全終点の絶対値和を比較する。ほかに [L15527](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index.md) と [L15696](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_index.md) に中央での正の重みの検査がある。
- [L15067](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index.md) は一様な始点標本から下の区間への初到達について二時計と終点を同時に比較する。M535–538 は奇数の逆数重みで全深さを扱い、M540 は終点を残した一次誤差で符号の相殺を検出する。
- [Nikzad・Frinkle・Bagherzadeh の公開稿、定理 2.22](https://hexagonmath.org/pdf/2611.00033v1#page=35) の入力点相異なる場合の積 $<4/3$ は M539 の含意を定数3まで与える。[M541](SHARP_JA.md) の比較も参照。M539, M541 は小さい計算で追う独自検算である。
- [L15645](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_index.md) は高い位置への初到達で日付と奇数回数を指定し、逆数の重みの最大値と逃走密度を結ぶ。上限を $2Y$ としたとき、中心となる始点の桁は同稿では上限の桁から発散する量だけ離す。M542–546 は上限の直下 $[Y,2Y)$ の整数を一人ずつ数え、奇数回数を指定せず、時刻だけでも判定する。[L15445](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_index.md) は指定時刻の合流人数の最大値と逃走を結び、[L15451](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_index.md) は上限の直下の逆数和で早い退出を分けている。特に後者とは早い退出を除く考え方が重なる。今回の $A$ の極限だけに独自性を主張する根拠はない。初上昇を共通の日付と終点で数えた (2) と、終点を残す累積分布の比較が次の照合対象になる。

## What this result does not prove

引用した研究稿での証明を全て独立に再検証したわけではない。優先性の確定、他の未査読稿への適用、今回の証明案の検証完了を意味しない。
