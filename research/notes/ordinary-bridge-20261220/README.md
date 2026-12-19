# 2026-12-20　長い接頭辞を保つ整数祖先の供給と限界

基準 main c5c872a。M20–M23 は独立査読前の作業番号。H72/H112/H133 は
OPEN、proves_collatz=false。一般証明の入力は P221 と初等算術。
前稿の部分空間定理は不要。

1. [M20–M22](RETURN_JA.md)：軌道の後半では、先の偶奇を保ったまま
   普通整数の小さい祖先を多数作り、初合流先と奇数手数も分散できる。
   ただし合流先の高さが足りず、元の始点まで引き戻せない。
2. [M23](LIMIT_JA.md)：1へ行く有理数の係数の極限。実数と2進の
   両方で近く、分子の三進桁も指定できることは、整数化とは違う。
3. 次は同じ固定軌道で、M22 の必要な高さを超えた初合流先を扱う。
   $h$ を固定した一奇数手接続では (21) の剰余類の**最小非負代表が
   許容長に入るか**が必要。$D$ を大きくするだけでは利得を失う。
   $S$ を変えた合同類の実現、後半での空語への勝利、初合流後の
   同一経路の延長を新しい改善として数えない。

## 有限の確認例

27 から44手目は3077、次は4616。2325からは3488へ進み、偶数手5回、
奇数手1回、偶数手2回で41へ着く。41は27から1手目。後続43手で3077に
着くので係数は $3^{33}/2^{52}>1$。これは M20 の局所公式の例で、
M21 の漸近仮定を満たす例ではない。

    .venv/bin/python -m pytest -q tests/test_shared_valuation.py tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py tests/test_rational_gap.py tests/test_ordinary_bridge.py
    shasum -a 256 -c research/notes/ordinary-bridge-20261220/SHA256SUMS

新規4件を含む73件成功。初回、7の第4手は偶数入力なので奇数入力直後を
選ぶテストを第5手に訂正。位数、文字通りの初合流、指定反例族での引き戻し、
分子の合同と終点を検査。無限の存在や密度を検証する有限証明書ではない。
accepted artifact なし。
