# 同期祖先と固定軌道の高い点 — 2026-12-13

基準 main 482a9a1。査読前の研究資料。正本は [台帳](../../../docs/CLAIMS_LEDGER.md)。
H112、非自明周期排除とも OPEN、`proves_collatz=false`。

## 再開順

2026-12-16 追補：[D10–D13](SHORT_RETURNS_JA.md)。同じ短時間窓での再訪語の
共通周期、2・3進の同時費用、倍幅帯での最適次数、固定源の高い点の
非集中条件、負周期との不一致の費用。上界と違い下界では始点を変える。
次は単一軌道で多尺度の合同を両立させる費用。記録更新が疎な場合は D12
の時間平均では足りない。下記の前回分のうち D8–D9 のみが D13 の直接の前提。
リポジトリ直下で `.venv/bin/python -m pytest -q tests/test_short_returns.py`
（4件、前回までの関連49件と合わせ53件成功）。この追補も作業証明。

1. [D8–D9](RECORD_LIMIT_JA.md)：固定非周期軌道の高い点の3進極限。
   奇分母正有理数を禁止し、有理例外を負周期からの有限ずれに分類。
   正有理数全体の排除は 179/64 で失敗（動く記録）。次は固定源で、
   無限に長い負周期の過去語、または非周期の3進極限を排除できるか。
2. [D5–D7](OFFSETS_JA.md)：相対帯で異時間差を対数個供給できるが、
   一つの短区間で高さを保つものは時間差が離れ、小さい差の範囲では共線。
   低い点を通る場合を同じ議論で数えない。D7 は周期最大点でも使えるが空の条件に注意。
3. [D1–D4](DISTRIBUTED_JA.md)：増大する法 $3^b$ で同期語の全手数
   閾値を $\exp(O(b/\log b))$ にする有限和の証明案。多項式上界や
   収縮供給は未証明。次は窓の長さを増やす代わりに差分の指数損失を抑える方法。
4. [原稿 UAC1–6](raw/collatz_universal_residue_cloud_2026-12-13.md)、
   [指定時刻の供給と必要コスト](raw/collatz_synchronous_cost_2026-12-10.md)、
   [共通ラベル](raw/collatz_common_label_growth_2026-12-11.md)。
   前回 [GD/OR 監査](../ratio-20261212/ONE_RECOVERY_JA.md) と
   [二重極限](../ratio-20261212/DUAL_LIMIT_JA.md) は別経路。
   周期側の入口は [仮数順位](raw/collatz_mantissa_rank_2026-12-13.md)、
   [ラン予算](raw/collatz_rank_run_budget_2026-12-13.md)、
   [隣接差](raw/collatz_rank_gap_localization_2026-12-13.md)。

## 中心稿の数理監査

* UAC1：$B_q$ が最初の指数に依存しない。交換の差は法 $m$ の単元
  $(2/3)(8/9)^j$、全長は不変。法 $3^r$ の不変性と最後の指数の CRT の
  互換性は $\gcd(2\cdot3^{q+b-1},d)\mid2\cdot3^{r-1}$ から確認した。
  2冪の指定は固定先頭語で奇数数 $h$ を消費し、追加精度 $h$ が必要。
  ここを落とすと整数性が保証されない。D3 は高精度側を別証明に置換する。
* UAC2–3：4手の同偶奇候補2個は法9で異なり、両方は失敗しない。
  6手なら3候補中2個。12手核は下記の有限検算に依存。停止木の
  $W_0>1$ の余裕がラベル種類数の対数二乗を吸収する。
  12番目の逆奇数手での切断に奇数源が必要で、単なる全源数とは区別する。
* UAC4：倍加を根側に置く順序が重要。可変の調整を後ろへ足す場合は
  補正幅が膨らむため、D5 では順序を変えた。定量版の回転ネットは
  既約分母に落とした後も誤差上界が保存される。短区間は存在量化である。
* UAC5：全合同類への密度は有限指定に限る。有限木の異頂点衝突は異なる
  アフィン関数の有限個の交点を避けられる。閉路等号や任意の大小比較は移せない。
* UAC6：根1に移した正整数源は逆係数未満。2未満なら源1しかなく、
  $L=2q$ から $q\ge3$ で矛盾。D4 は同じ障害を増大精度の新しい費用で作る。
  根に向かう祖先と、その根からの固定された順軌道は別。

以上の主要論証に反例は見いだしていない。正式認定や文献上の優先権の主張ではない。
UAC 以外の同梱稿は、前回の GD/OR を除き一般証明の全面査読をしていない。
新しい外部定理は不使用。D6–D7 は内部 P220/P221/P242/P267、D9 は
P267 の方法を符号付きに再証明。ラン予算の有限結果に記載の EXT17 依存は残る。

## 原本・検算

提供 ZIP collatz_joint_research_handoff_2026-12-13.zip の SHA-256 は
`dd6a1c98e337fe2e20931e1594c483beb2dc2271e346d8671bcdb609c5a5e2e9`。
全31エントリを [raw](raw/) に収録。内蔵 [SHA256SUMS](raw/SHA256SUMS) の
30件一致。別添依頼文も同名ファイルと一致。過去の指示は資料であり自動実行しない。
GD/OR の原稿は前回と同一、今回は検証コードも到着した。

リポジトリ直下から：

    shasum -a 256 -c research/notes/residue-20261213/SHA256SUMS
    (cd research/notes/residue-20261213/raw && shasum -a 256 -c SHA256SUMS)
    .venv/bin/python -m pytest -q tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py
    uv run --no-project --with numpy python -I research/notes/residue-20261213/raw/collatz_universal_residue_cloud_2026-12-13_verify.py

ほかの同梱検証器は下記各ファイルに対し
`.venv/bin/python -I research/notes/residue-20261213/raw/<ファイル名>`。
今回の関連テスト49件通過。独自検算は差分後の有限指標消去、窓の小例の順再生、
D7 の移送、179/64 の有限持ち上げ等。一般命題の証明を代替しない。

同梱11本も全て終了コード0。UAC は $F_{\min}(12,29)=2$、
$F_{\min}(12,41)=5603$、重み下界の分子 1280998626621720788175944、
分母 $2^{80}$、順再生122件。逆・順 DP 比較は $q=12$ 行で全長ごと、
全段全セルの比較ではない。以下は他10本の実行ログ末尾抜粋で、独立証明ではない。

- [collatz_greedy_dominance_2026-12-13_verify.py](raw/collatz_greedy_dominance_2026-12-13_verify.py)：all finite checks passed; proves_collatz=false
- [collatz_layer_decoder_2026-12-13_verify.py](raw/collatz_layer_decoder_2026-12-13_verify.py)：total 192259
- [collatz_layer_gap_2026-12-13_verify.py](raw/collatz_layer_gap_2026-12-13_verify.py)：, 'profile_capacity': 50528, 'cumulative_order': 39748, 'phase_gap_sum': 21088, 'gap_recurrence': 21298, 'sparse_identity': 3235, 'rational_cycles': 3235, 'repeated_profiles': 52}
- [collatz_mantissa_rank_2026-12-13_verify.py](raw/collatz_mantissa_rank_2026-12-13_verify.py)：{'pair_tests': 130816, 'general_gap_checks': 56836, 'rank_sets': 4370, 'rank_inversions': 562, 'ordered_sets': 4038, 'gap_checks': 49139, 'single_correction_sets': 1113}
- [collatz_odd_phase_budget_2026-12-13_verify.py](raw/collatz_odd_phase_budget_2026-12-13_verify.py)：total 11184
- [collatz_one_recovery_obstruction_2026-12-13_verify.py](raw/collatz_one_recovery_obstruction_2026-12-13_verify.py)：{'canonical_root_classes': 2046, 'terminal_crossing_classes': 1024, 'all_odd_sibling_checks': 572, 'convergent_root_sibling_checks': 15}
- [collatz_rank_gap_localization_2026-12-13_verify.py](raw/collatz_rank_gap_localization_2026-12-13_verify.py)：{'sublevel_checks': 122882, 'tail_checks': 77470, 'sets': 15494, 'regular_edges': 3806, 'chain_count': 29583, 'gap_divisibilities': 33389}
- [collatz_rank_run_budget_2026-12-13_verify.py](raw/collatz_rank_run_budget_2026-12-13_verify.py)：all checks passed; conditional on EXT17, no primitive integer cycle with V<=3
- [collatz_recovery_budget_2026-12-13_verify.py](raw/collatz_recovery_budget_2026-12-13_verify.py)：multi-excursion witness verified in finite corpus; all checks passed
- [collatz_rotation_entropy_2026-12-13_verify.py](raw/collatz_rotation_entropy_2026-12-13_verify.py)：all exact finite checks passed; proves_collatz=false

検証器未同梱の common_label_growth、cycle_rank_defect、low_shadow_diophantine、
low_shadow_root_sparsity、odd_shadow_minimum、synchronous_cost は本稿で再実行なし。
