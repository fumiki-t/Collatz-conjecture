# M724–746　高さが大きく動く軌道、帯の終点数、短時間の上昇

2027-01-01。基点 [0502e6e](https://github.com/fumiki-t/Collatz-conjecture/commit/0502e6e3772e0c491964173fc04e53be37717bba)。[前回の索引](../record-clocks-20270101/README.md)。H72、H133 は OPEN。proves_collatz=false。

**今回の問い**　仮に1に到達しない正の軌道があるとき、長い時間をかけてゆっくり増える場合と、短い時間に増減を繰り返す場合を、どこまで区別できるか。奇数から次の奇数へ $2^{v_i} y_{i+1}=3y_i+1$ と進む。$h_i=\log_2 y_i$、$\alpha=\log_2 3$ とする。

## 一本の軌道への制約

1. [M724–728](BUDGET_JA.md) は [M721–723](../record-clocks-20270101/ONE_PATH_JA.md) にあった高さの変動の条件を除去する。入口の対数高さの固定割合以上の長さなら、重なりを許し、個数を制限せず和集合を評価できる。[M5–6](../mixed-budget-20261216/DICTIONARY_JA.md) に依存する CONDITIONAL。
2. [M729–730](DRIFT_JA.md) は幅2の帯の下端が $U2^{\delta i}$ と動く場合も扱う。外れが固定個までで最長滞在は $\log_2 U/(\alpha-\delta)$ に漸近する。下界構成と境界の選択が高々2回しか切り替わらない補題は OPEN、上界は CONDITIONAL。
3. [M737–740](SWITCH_JA.md) は異なる短周期語を切り替える回数を、累積奇数手数の直線からのずれに応じて制限する。臨界密度へ近づく場合の利得を含む。OPEN。
4. [M741–744](RANK_JA.md) は $J+1$ 個の相異なる奇数のうち、端点を含めて重ならず2倍を超えて上がる区間を扱う。開始点 $a$ ごとに $h_b-h_a>1+\tau/(1+h_a)$ と少し厳しくしても、その最大個数 $D$ は
   $$
          \sum_{i=0}^J(1+h_i)^{-2}\ll 1+h_0+D,\qquad
          1+h_0+D\gg J^{1/3}
   $$
   を満たすという証明案。$\tau>0$ は小さな絶対定数。外部の対数近似定理を使わない版は OPEN。行列・代数的整数と有限差分を使う。M6 を仮定すると後者は任意の定数倍を超える。
5. [M745–746](LOCAL_JA.md) は先行稿 L14152 の局所評価を仮定する CONDITIONAL。固定した非反復軌道または最小点からの原始周期列なら、任意の固定 $\epsilon>0$ について
   $$
      b-a\ll_\epsilon(1+h_a)^{103/128+\epsilon},\qquad
      h_b-h_a>1+c_\epsilon (1+h_a)^{-103/128-\epsilon}
   $$
   を同時に満たす互いに時点を共有しない上昇区間が $\gg \sqrt J\,(\ln\ln J)^{3/2}/(\ln J)^{4.06}$ 個必要になる。単なる上昇数の次数は先行稿と重なる。各入口での時間制限・余裕と、全点の高さによる重みを併記した。

特に M727 では、各窓の両端が帯内で固定個以下の外れを許し、窓長は $\eta\log_3 y_{\rm start}$ 以上とする。各窓で別々に幅2の帯を選んでも、固定非反復軌道または増大する原始周期列で覆われる奇数遷移の割合は高々
$$
                    (\alpha-1)/(2\alpha-1)+o(1)=0.269577\ldots+o(1).
$$
開始位置の割合ではさらに $(1-\eta)_+$ が掛かる。短い区間まで無制限に含める強化には $2^m-1$ の反例がある。

## 全軌道を合わせた終点数

[M731–734](PRESSURE_JA.md) と [M735–736](WIDE_JA.md) は OPEN。帯の倍率 $R\ge2$ を固定し、外れ率を任意にしたときの終点数の指数を導く。終点は帯内、帯は軌道片ごとに選べる。区間の長さは $2\cdot3^n$ で、$n$ は奇数遷移数。幅2で上側だけの外れを許す場合には、待ち行列への印の配分だけで指数の明示式が出る。両側への外れが可能な場合は、上側と下側の同時発生条件を使う。

一本の軌道への帰結として、十分大きい $U$ で $L\ge U^{0.1978}$ 個の相異なる連続奇数点のうち **5.319% 超** が $[U,2U]$ の外にある。前回の [M714](../record-clocks-20270101/BAND_JA.md) は 5.27% 超。さらに $[aj^2,3.8aj^2]$ の場合の保証を M736 で 770 ppm 超とした。固定した $a>0$、十分大きな $M$、$M\le j\le2M$ での主張である。

## 比較と自己監査

* [L14152](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof.md) は上昇数だけなら三乗根より強い。M744 の一般版を得た後で重複を見つけ、別証と M745–746 を追加した。有限漸化式の高さについては [L10895](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/L10895_finite_binary_recurrence_height/_proof.md) も参照。M742 ではシフト行列の小行列式を直接使う。
* [L15819](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index.md) は有界個の有理参照、[L16080](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/_index.md) は周期での上昇と帯外時間を扱う。M725 では区切りの全位相を平均し、動く個数の区間に対し固定次元の結果を使う。
* [L16079](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_proof.md) と M711 の重み付け、[L16102](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_index.md) と M735 の幅4までの計数には重複がある。M737–740 の多項式の構成と先行稿 L15467 との関係は [本文](SWITCH_JA.md) に記した。公開稿と査読済み論文は証拠水準が異なる。優先性は未判定。
* M724 で低い隙間を切る位置、M725 で重複を切った後の短い片、M734 で先頭の外れと終点の重複、M736 で遠い位置の依存性、M738 で符号のある項、M744 の二進列の有限長、M745 の傾きを替えた後の等号を重点的に再検討した。独立数学監査は未実施。既存の claim status は変更していない。

## 再現方法

リポジトリの根で次を実行する。

~~~bash
python -m pytest -q tests/test_budget724.py tests/test_drift729.py tests/test_pressure731.py tests/test_wide735.py tests/test_switch737.py tests/test_rank741.py
sha256sum -c research/notes/height-variation-20270101/SHA256SUMS
python scripts/build_claim_index.py --check
python scripts/check_markdown_links.py
python scripts/research_health.py --strict
~~~

## What this result does not prove

有限検算は整数恒等式、短い全列挙、構成例、数値不等式に限る。上昇の個数・長さ・倍率への制約を同時に満たす軌道はまだ排除できない。終点数の指数は同じ一つの整数の軌道上の出現頻度ではない。発散軌道の不在、非自明な正整数周期の不在、反例の存在のどれも示していない。次は、M746 の短い上昇の直後に増加を打ち消す下降があり得ることを利用し、その両方に同じ整数の剰余を課す。
