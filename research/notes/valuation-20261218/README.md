# 2026-12-18　実軌道でしか成立しない例外を探す

基準 0813301。一般証明案・独立査読前。番号は作業用。採用済みの主張変更なし。
H72/H112/H133 は OPEN、proves_collatz=false。

## 再開するなら

1. [M13](SOURCE_JA.md) を先に読む。任意の永久係数安全語に対し、毎二倍尺度で
   普通整数候補を独立に選び、短区間の小残差の集団から同じ一つの始点を回復する。
   前提は初等算術のみ。疎な尺度では候補が動く反例がある。通常整数性の判定であり、
   その集団を禁止したわけではない。
2. [M12](BARRIER_JA.md) は永久安全で臨界、強い算術的予測困難性を持ちながら
   有理数ですらない2進源の存在証明。独立ビットは形式モデルの構成にのみ使う。
   真の始点に対応する例外がない点が重要。
3. [M9–M11](PREDICTION_JA.md) は異なる補正項の符号付き予測と、真の源でだけ
   例外的に小さい指定素数外の積。前回の [M4–M6](../mixed-budget-20261216/DICTIONARY_JA.md)
   の二基底法を拡張。外部定理が必要、閾値は非有効。
4. [M7–M8](ENERGY_JA.md) は別経路。異なる時刻・移動する有理数への接近を
   同時に測る。高さ下限は不要だが、同じ反復を重複して課金できない。
   [M2](../mixed-budget-20261216/SWITCH_JA.md) と比較。

## 次の課題

* M13 の同じ小残差を $2$ の冪だけで説明できる場合が核心。実現整数なら
  まさにそうなる。これを確率論で否定しないこと。H112 の全予算での
  係数最大性と併せ、小残差を生む集団から別の合法な祖先を取り出せるか。
* M12 の形式的な予測下界を、固定正整数だけにある M11 の例外にまで延ばすのは
  未証明。末尾の自由ビットを選び直せないため、M12 の独立確率を流用できない。
* 周期の補正項の大きさと既約分母を混同しない。自明周期でさえ M11 の
  無移動下界を満たす。任意の非自明周期を排除したとは言えない。

## 有限の回帰検査

    .venv/bin/python -m pytest -q tests/test_shared_valuation.py tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py
    shasum -a 256 -c research/notes/valuation-20261218/SHA256SUMS

新規8件を含む65件成功。符号、実・各素数の積、同一退出、混合語、
予測の分母、切断和、端の選択肢、短区間からの源復元、疎なリフトを検査。
一般命題は有限データを前提にしない。漸近・確率・無限語の機械証明ではない。
accepted artifact の生成なし。
