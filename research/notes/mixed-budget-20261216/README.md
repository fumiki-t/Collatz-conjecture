# 反復・辞書・部分語数の共通予算 — 2026-12-16

基準 main b0948be。一般証明案（独立査読前、M 番号はローカルの識別子）。
[正本台帳](../../../docs/CLAIMS_LEDGER.md)への昇格なし。H72/H112、非自明周期とも OPEN。
proves_collatz=false。

## どこから再開するか

1. [M1–M3](SWITCH_JA.md)：異なる有理の影をつなぐ際、最初の正整数のビット数を
   一度だけ足す。符号つきの和には非零接頭和が必要。M3 は同じ周期を有限回
   つないで初期値費用を消す。固定個の長い区間限定、高さ下限は不要。
2. [M4–M6](DICTIONARY_JA.md)：高さ下限を追加して、同じ長語に何度も払う費用を
   一度にする。コピーごとの部分和の実近似、二基底の選択、グラフの鎖の辺数を
   特に独立に点検してほしい。係数付きの局所評価であり、開始閾値は非有効。
3. 過去の [D10–D13](../residue-20261213/SHORT_RETURNS_JA.md) は短時間の同じ剰余、
   [J6](../ratio-20261212/DUAL_LIMIT_JA.md) は正規化高さの代数性等の下での
   **一つの反復**。今回の一般証明はどちらにも依存せず、J6 の結論全体を置き換えない。
4. [文献と重複範囲](../../../docs/LITERATURE.md)：Weaver 173 と Mahler 235 は
   公開研究稿、採用した前提ではない。超線形性のみを新規結果としない。
   証明入力は Bilu の定理 2.3。浮動小数点、EXT08、外部停止データは不使用。

## 次の反証可能な課題

* 低い通常値を通ると M4 の実誤差は指数小と限らない。そこでは M1 の接頭和を
  使えるが、単純な代入では同じ語に複数回課金する。この二条件の接合を調べる。
* 高複雑度の場合、部分語が全て別でも、そのアフィン補正が小さい数の共通係数
  と2・3の単項式で書けるか。M5 の形式次数と部分和の実近似を同時に保つ必要がある。
  特に合流候補のない極値源にそのような表現を強制できるかは未証明。
* 任意個の片へ M5 をそのまま拡張する案は**反証済み**。$x_0=2^n-1$、
  $T=n+\lfloor n/2\rfloor$ を一文字の辞書 0,1 で刻む。対数費用は両方ゼロ。
  最初の $n$ 手は増大し、残りは半減より遅いか同じなので
  $x_i\ge(3^n-1)2^{-n/2}$（$i\ge n$）。$3^2>2^3$ より高さ下限を満たすのに
  $T>\log x_0+n/3$ となる。辞書語数だけでなく使用片数を固定する必要がある。
  コピー数と次元が固定でなくなる。始点が変わるので永久逃走ではない。
* 初期値のビット数を持たない一様な有限降下を M5 から主張しない。周期でも
  反復のない複雑な一周が残る。

## 有限検算

リポジトリ直下で以下を実行。新規4件、関連計57件成功。
一般証明の計算機認証ではない。新規の accepted artifact はない。

    .venv/bin/python -m pytest -q tests/test_mixed_precision_budget.py tests/test_short_returns.py tests/test_distributed_cloud.py tests/test_dual_limit.py tests/test_window_decoder.py tests/test_recovery_packing.py tests/test_ratio_supply.py tests/test_coherent_ternary.py tests/test_self_sampled.py tests/test_precision_rigidity.py
    shasum -a 256 -c research/notes/mixed-budget-20261216/SHA256SUMS

混合語の通常整数リフトと順再生、空区間と同一中心、M2 の定数誤差反例、
コピーの部分和、短い分岐の戻り、辺数の保存を確認。数列の線形独立性、
無限部分列、十分大きい閾値を有限データで判定していない。
