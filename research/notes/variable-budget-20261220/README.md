# 2026-12-20　奇数手数を動かしたときの集中と周期

基準 main a71b2ec。M29–M34 は独立査読前の作業番号。外部定理や有限計算に
依存しない。H72/H112/H133 は OPEN、proves_collatz=false。

1. [M29–M30](MODEL_JA.md) 同一地点で手数を変えると密な成功例があり得る。
   短い範囲の全成功を一つの有理数対で同時に記述する。
2. [M31–M33](RIGIDITY_JA.md) 密な成功なら有界周期の長い実部分語と
   成功予算の長い等差数列が必要。そのような地点は同じ尺度では有界個。
3. [M34](COUNT_JA.md) 閾値 R での分布上界、固定源と頻度極限への帰結。

再開するなら、少数の孤立した成功しかない場合に何が必要かを調べる。
固定地点・固定予算の二種類の上界を独立確率のように掛けないこと。
M29 の CRT 構成は始点を動かす。補助有理周期は正整数周期ではない。

## 有限の回帰検査

    .venv/bin/python -m pytest -q tests/test_shared_valuation.py tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py tests/test_rational_gap.py tests/test_ordinary_bridge.py tests/test_bridge_incidence.py tests/test_variable_budget.py
    shasum -a 256 -c research/notes/variable-budget-20261220/SHA256SUMS

新規4件を含む82件成功。M29 再生と一桁欠損、負の周期の復元、
指定反例族での残差変換、冪の差と分母を検査。初回に3手目と4手目の
期待値を取り違えたため、復元点の前後を各3手再生して確認する形に訂正。
一般証明の機械検証や accepted artifact の生成はしていない。
