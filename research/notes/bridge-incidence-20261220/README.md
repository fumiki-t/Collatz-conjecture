# 2026-12-20　初合流点まで戻せる接続の集中制限

基準 main 3749a59。独立査読前の理論ノート。M24–M28 は作業番号。
H72/H112/H133 は OPEN、proves_collatz=false。外部定理・有限表に依存しない。

* [M28](MULTI_JA.md) が初等的な入口。固定した全長と奇数手数なら、
  共通接頭辞が長い二経路は、ほぼ同じ時刻に合流できない。
  接続の形を限定せず、改善倍率が劣指数に収まる範囲を一括できる。
* [M24–M25](BRIDGE_JA.md) は接続に奇数手を一つだけ許し、改善倍率の
  制限を外す。一地点での重複度は2が鋭い。近接する地点群から二本の
  補助有理軌道を復元する。
* [M26–M27](WINDOW_JA.md) は短い接続を補助軌道の決定性、長い接続を
  三点の行列式で制御する。任意の連続 $q$ 地点で $O(\sqrt{q\log(2q)})$。
  $q$ は帰着経路の全奇数手数。元の軌道は固定でも可変でもよい。

## 再開するなら

[M22](../ordinary-bridge-20261220/RETURN_JA.md) による高さ障害を越えても
一様な高頻度供給はない。次は初合流点の前後で奇数予算を動かし、
同じ元の始点に対する厳密改善が必要な場合だけを抽出したい。
固定 $q$ の疎性は異なる $q$ の和や一度の成功を制御しない。
M25 の補助有理数に、分母確認なしで軌道の偶奇を与えてはならない。
補助軌道上の周期と正整数周期は別物。

## 有限の回帰検査

    .venv/bin/python -m pytest -q tests/test_shared_valuation.py tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py tests/test_rational_gap.py tests/test_ordinary_bridge.py tests/test_bridge_incidence.py
    shasum -a 256 -c research/notes/bridge-incidence-20261220/SHA256SUMS

新規5件を含む78件成功。二候補例の順再生、二窓の残差変換、指定反例族での
二進・三進付値、奇分母の境界、逆像幅の両端を検算した。
一般証明の独立検証や計算証明書ではない。accepted artifact なし。
