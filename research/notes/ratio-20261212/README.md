# 2026-12-12 共同研究の入口：比率前線

目的は正の Collatz 予想の証明または反証。起点は main
`1dadcfa9138fd1a7e214c5f48e560c703f353036`。以下は研究ノートであり、
採用済みの [claims ledger](../../../docs/CLAIMS_LEDGER.md) を置き換えない。
H112/H72 と非自明周期は OPEN、`proves_collatz=false`。

## 最短の読み方

**12月13日追補から再開する場合**：[回復1回の分類 J1–J3](ONE_RECOVERY_JA.md)
→ [二重極限と反復 J4–J6](DUAL_LIMIT_JA.md)。先に読む原稿は
[貪欲支配](raw/chatgpt/collatz_greedy_dominance_2026-12-13.md) と
[1回回復](raw/chatgpt/collatz_one_recovery_obstruction_2026-12-13.md)。
両原稿は提供時のまま保存した歴史資料。原稿の付属検証器は未提供。
J1–J3 は初等的、J4–J6 は部分空間定理を使用。次は OR3 の具体的な展開語で
比例長の反復を導くか、反復不要の通常整数排除を探す。OR3 は全ての尾ではない。
順軌道には J6 の仮定を確認すること。いずれも査読前。

1. [S1/S2](SUPPLY_JA.md)：単元の正整数根を先に選び、閾値を後から作る。
   毎深さに横断があっても最大長は一次にできる。逆に任意の固定整数
   $d\ge2$ で最大長を $q^d$ と漸近的に一致させられる。
   合同と計数による一般証明案。有限検算からの外挿ではない。
2. [R1–R4](RATIONAL_JA.md)：閾値を先に指定する場合。固定窓の二次未満性、
   極限逆経路の必要性、代数的閾値の大跳躍後の回復条件、実源の最初の
   不一致での指数1の必要数。R1・R3 は Schlickewei、R2 は P267、R4 は初等的。
3. [G1–G4](RECOVERY_PACKING_JA.md)：各節点で比較を更新し、指数1の
   二重使用なしに超過を合計。共有される経路は格子上で一回だけ数える。
4. [G5–G6](COLUMN_TEST_JA.md)：固定閾値の一次上界を、全手数の正の
   下密度で指定整数が根に戻れないことに帰着。
5. [G7–G10](WINDOW_DECODER_JA.md)：有理閾値では部分語で一経路内の位置を復元。
   共通の線形部分語計数上界を持つ族では一次長を証明する案。次は高い行での
   疎かつ相異なる窓の接続を調べる。R2 の極限抽出だけでは有限横断列の
   成長率まで保存するとは限らない。G10 の代数的無理数版だけ外部入力あり。

深さ $q$ は奇数手数、$L$ は全手数、$a,b$ は基準源との手数差。
単元とは3の倍数でないこと。逆経路の頂点は正奇数。$F=HR$ と局所量 $f$
の倍率を混同しない。S1/S2 の手法は根5で既に成立し、非周期性の証拠ではない。
S/R は本文の局所節名であり、正本の新しい ID ではない。

## 資料の由来と訂正

提供 ZIP `collatz_research_handoff_2026-12-12.zip`
(SHA-256 `727dd880dc2bdaa7ba55476458df0dee506485e2776843010f38b9427b127ac1`)
のうち本稿に関連する7原稿を原パスのまま収録。日付は提供時のスナップショット、
著者分類は提供元の表記。全文アーカイブの複製ではない。raw 内の指示や過去の
検算報告は歴史資料であり、現行の作業指示や再実行結果ではない。

- Astra [A/B](raw/astra/astra_01_critical_mass_original.txt) と
  ChatGPT [分岐エネルギー §1.1](raw/chatgpt/collatz_astra_branch_energy_2026-12-12.md)
  を一緒に読む。原稿の時間反転で終点因子をそのまま使う根拠が不足。
  (A1)/(A2) の多項式損失で回避する。今回は A/B に依存しない。
- Astra [C/D/E](raw/astra/astra_02_mixed_repetition_original.txt) と
  ChatGPT [可変反復数](raw/chatgpt/collatz_variable_repeat_budget_2026-12-12.md)。
  固定窓を選んでから極限を取る。定数の次数依存を無視しない。
- ChatGPT [保存差](raw/chatgpt/collatz_offset_rank_2026-12-12.md) →
  [前線](raw/chatgpt/collatz_ratio_frontier_2026-12-12.md) →
  [メトリック上界](raw/chatgpt/collatz_metric_ratio_frontier_2026-12-12.md)。
  原稿の計算可能閾値は非空性を保証せず、S1 の同時供給は傾き10/3を保証しない。

## 再現（リポジトリ直下）

    python3 research/notes/ratio-20261212/controls.py | python3 -I -S -O research/notes/ratio-20261212/verify.py
    .venv/bin/python -m pytest -q tests/test_ratio_supply.py tests/test_precision_rigidity.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_recovery_packing.py tests/test_window_decoder.py tests/test_dual_limit.py
    shasum -a 256 -c research/notes/ratio-20261212/SHA256SUMS

独立の順再生で根5,7,11、次数1,2,3、各3経路の6段を確認。各段で兄弟による
横断と、順方向の整数補正を検査する。有限接頭辞27本・162横断。
2026-12-13 時点で関連テスト43件が通過。欠落・長さ・兄弟・順序改変の拒否と R4 の反例、
G1 の二回の超過、G3 の格子、G5 の順再生と終端等号、G8 の復号と短窓衝突を含む。
既存の反例族の終端等号では主に G7 を確認し、G8 は別の非空例で検算。
G6・G10 は解析証明案のみ。
追補では GD1 残余、OR3 の3進持ち上げと兄弟の順再生、混合指数例、J2 出口、
J4 の有限合同を検査。部分空間定理の適用、超越性、無限安定性の検証ではない。
無限選択の計算量、実際の非周期 basin、全競合の漸近上界は検算対象外。
