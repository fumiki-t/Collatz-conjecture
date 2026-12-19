# 2026-12-20　固定軌道と、分母を許したときの高さの変化

基準 main 527049d。M14–M19 は独立査読前の一般証明案の節番号。
正本の採用・昇格なし。proves_collatz=false。

## 再開点

1. [M14–M15](HEIGHT_JA.md)：仮想非周期の合流類を一つ固定する。
   P270 から始める初等的な分母別最小化公式。最小値は1まで下がる。
   閾値を一段移したときの同値条件は最小点のうち**存在**で判定する。
2. [M16–M19](GAP_JA.md)：M16 の超過分類と下からの偽改善には
   部分空間定理不要。M17–M19 は Schlickewei を用い、動く有理係数の
   観測間隔、固定軌道上の密度、M14 における分母の必要量を制限する。
3. 未解決：厳密更新の整数最小点 $z_k$ は全て法6の試験を避け、
   $z_k\sim (3/2)^k$。前段最小点を偶数除去と一奇数手で運び、偶数を
   戻した点と同じ未来を持ち、それより正規化高さが厳密に低い。
   この二整数の**初合流まで**の長さ・奇数手差を同じ合流類で束縛できるか。
   M18 は一軌道上での頻度であり、移動する $z_k$ にそのまま適用できない。
   真の整数境界は P243 の係数。分母を落とした後に利得が残る保証が必要。

## 有限の回帰検査

    .venv/bin/python -m pytest -q tests/test_shared_valuation.py tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py tests/test_rational_gap.py
    shasum -a 256 -c research/notes/rational-gap-20261220/SHA256SUMS

69件成功（新規4）。長さ10までの全語の逆算と床公式、法6判定の
一段逆像、指定 adversarial families の語順・分母消去、偽改善を確認。
非周期軌道、最小値の存在や漸近定理は有限検査の対象でない。
計算証明書・accepted artifact なし。H72/H112/H133 は OPEN。
