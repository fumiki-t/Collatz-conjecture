# 比較した研究と今回の自己検算

2026-12-31。新規性の判定は保留。リポジトリ上のラベルや草稿を学術誌の査読結果と同一視しない。

## 到着時刻と位相

- plasma-ai の [L14158](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index.md) と [論文稿の到着分布](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L80-L138) を比較した。固定目標での正規密度と非定数周期関数の積、絶対誤差和と最大誤差の制御は既出。同稿の [変動に関する箇所](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L534-L583) には分布微分もある。[Weaver 175](https://rstation.ai/problems/collatz/papers/175) も軌道最小値に対する位相測度の特異性などを所定の入力の下で扱う。M553 は早期上昇を切った場合に、微分で生じる可算原子の畳み込みを反転する。
- [L15645](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_index.md) は上限を動かし、到着値別の時刻と奇数回数とを同時に指定する近い先例である。主域の条件は同稿の記号で $b\le L-a\log L$。本稿は上限の半分から上限直下までの等重みの始点で $b=L+O(1)$ の領域を扱い、初期の語を保持する。初期生存率を掛けずに深い位置の近似を延長する根拠はない。
- [L15451](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_index.md) には上半分からの退出と補正積、[L14532](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_index.md) には退出点の手前を使う密度回収の先例がある。重みと計測する量が異なる。[rStation 249](https://rstation.ai/problems/collatz/papers/249) の定理1は上限より冪で小さい始点の相異なる初通過値を数える。[223](https://rstation.ai/problems/collatz/papers/223) は両側の境界を置く。
- [M547](AUDIT_JA.md) の漸化式は Spitzer の方法の適用。最初に厳密に上がる時刻で積を分ける方法も標準的な停止時刻分解である。
- 今回特に照合対象としたいのは M548 (1) の二種類の誤差と初期語、M568 の片側切断、M572 の日付だけの射影である。今回確認した資料の範囲でこれらと同じ仮定・結論の定理は確認できなかった。公開稿の全ての帰結を調べ尽くしてはいない。

## 周期と有限の入力

- [rStation 210](https://rstation.ai/problems/collatz/papers/210) は最小値の2倍以上の奇数の**割合**などを扱う。M565 は最大値と最小値の比の全分母での下界であり、割合の改善は主張しない。M562 の衝突と [Gu](https://arxiv.org/abs/1809.07364) の関連、M564 の数値入力は [証明稿](CYCLE_JA.md) に記載した。大きい分母での漸近的な幅だけを比較してはならない。
- [Barina](https://doi.org/10.1007/s11227-025-07337-0) の全始点の有限確認は M571 の逃走への適用と M572 の外部入力。M570 にこれは要らない。M556 の短縮は M541 の高い部分についての独立計算である。強い補正積の既報は [M541 の比較](../signed-windows-20261231/SHARP_JA.md) を参照。

## 自己検算で落ちた案

- M556 の境界で、全長に最悪の幅 $1/2048$ を使う旧案は誤り。長さごとの費用を足すと $0.1$ を超える。最終長 $a$ に応じた幅 $2^{10-a}$ を使う修正により $0.001$ 未満となる。直接の二重和と誤った定数幅を [別実装](../../../tests/test_reverse556.py) に残した。主区間はアフィン合同の判定と逆木の列挙で二重に確認した。
- M563 の不等号を等号まで広げると、抽象的な整数の繰り上がり列だけなら反例がある。軌道の反例ではない。
- M567 の単純な平均では隣接差が望遠和になり、大きい変動を取り出せない。M568 は右側を切ってから和を取る。この量の極限の符号は未決定。
- M550 ではある日に混じった再到達を別の日の初到達から引く。終点ごとの最大値を先に取った上界が必要である。

## What this result does not prove

文献上の優先性、一般証明の監査完了、逃走と非自明周期の排除はいずれも主張しない。
