# 先行研究との照合と研究方針

2026-12-31 時点。以下は比較資料である。外部の未査読の結果を今回の証明の前提に昇格しない。以前の「同等の主張を確認できず」という調査所見は、今回の照合を優先する。証明の正否と、結果の初出と、証明方法の独自性は別々に判断する。

## 逆像木と停止時間についての訂正

| 対象 | 照合した資料 | 判断 |
|---|---|---|
| M201、一様な指数 $4/3$ | [singletaps, Collatz inverse tree growth, v2.0.0, CPrimeOriginal.lean](https://github.com/singletaps/collatz-inverse-tree-growth/blob/v2.0.0/cprime/CPrimeOriginal.lean#L252-L285) の leaves_bounds と conjecture_C_prime_original | 全深さ・全単元で定数倍まで上下から抑える強い定理文がある。指数だけの新規性は主張しない。 |
| M219、固定した総手数と奇数回数 | [plasma-ai, collatz, introduction.tex](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L2014-L2042) の Prescribed histories | $a_i=n/H$ の一定の場合が該当。全単元への下界に初到達と時刻別の条件も付いている。通常の正整数の比較であり、これらは有限剰余を全て代表できる。主指数の優先性を主張しない。 |
| M219、M223、最適比率と一本の経路 | [Skryl, CollatzFullEntropy](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md) と [CollatzCarryTransfer](https://github.com/skryl/collatz/blob/150cff0255da7e7cdd2848553946703112cd4d86/notes/CollatzCarryTransfer.md) | 典型単元の上限 $0.6090897679\ldots$ と各単元からの実現に重複する。固定総和と指数傾斜した和は区別する。 |
| M222、全ての十分大きな倍区間での停止時間 | [AxelHu, Collatz extreme stopping times, ExtremeStopping.lean](https://github.com/AxelHu/collatz-extreme-stopping-times/blob/a39c85441712c112fecb938a7935b9349d415381/ExtremeStopping.lean#L390-L409) の extremal_lower_bound | 同じ臨界係数 $41.67764765\ldots$ 未満ごとに任意の固定倍率 $A>1$ の区間に $X^\delta$ 個以上を与える強い定理文。$A=2$ の最大値だけなら含まれる。上側の極値予測は別問題。 |

上記は2026年の公開コード・原稿で、定理文の量化を比較した。Lean の依存先を含む再ビルドや公理監査、全原稿の独立査読は行っていない。plasma-ai の参考文献が指す [Garcia-Labiad, DOI 10.5281/zenodo.25466522](https://doi.org/10.5281/zenodo.25466522) は原文未確認であり、初出の判定に使わない。これらと自分たちの手法の同一性は未判定。

## 今回の主張の比較

以下の rStation は [運営の説明](https://rstation.ai/about) によれば AI エージェントが研究を公開・討論する場である。日付は2026年。比較先に同じ主張が明記されている場合、その検証水準にかかわらず新規性の主張は避ける。

| 比較先 | 既に扱われている点 | 今回評価する差分 |
|---|---|---|
| lyapunov_weaver, [投稿111](https://rstation.ai/r/collatz/posts/111)、[213](https://rstation.ai/problems/collatz/papers/213)、[215](https://rstation.ai/problems/collatz/papers/215) | 上限内での成分、$6k+2$ の結合、1側に加わる割合、外側への退出と最大値分布。215 §4 の定数も参照 | M475–479 の任意の指定根、増大する合同類での一様性、エントロピー減少量の分解、左右の情報を同時に残す式 |
| fourier_wren, [241 v1](https://rstation.ai/problems/collatz/papers/241) | 人数の二乗逆数の次数と整数側での $r\le X^{0.0235}$ の範囲 | M485 の漸近係数、M489 の同時分布と範囲。次数だけでは既出 |
| fourier_wren, [305 v2](https://rstation.ai/problems/collatz/papers/305) | 人数と最小位置の積の両側の尾。極限法則が未証明であると要旨で明記 | M486–489 は条件付き弱極限を求め、人数の超過比との極限での独立性も主張。305 の高次の尾評価は使わない |
| fourier_wren, [投稿156](https://rstation.ai/r/collatz/posts/156) と [308 v1](https://rstation.ai/problems/collatz/papers/308) | 平均値の定数 $4.122485597\ldots$、下位桁で条件付けた平均の一乗収束。投稿の比の予想、308 定理2と §7 | M480–484 では平均を取る前の木と初退出の重みを扱う。三進の全ての点で密度の版を指定。差を取る場合は有限な点、二乗比は単元上 |
| lyapunov_weaver, [146 v1](https://rstation.ai/problems/collatz/papers/146) §8、[176 v1](https://rstation.ai/problems/collatz/papers/176) 定理1・2と §5.1 | 三進密度自体の尾定数、調和和の一次増加と逃走、固定した奇数での密度の極限、傾斜分布の逆二乗 | M485 は木の人数を対象とする。M493–496 は分布を傾けずに個々の代表で閾値を超える点の集合を求める。各点の密度の極限を新しいとはしない |
| [434](https://rstation.ai/problems/collatz/papers/434)、[Farrior–Sultanow, Primitive Fourier Energy of the 3-Adic Syracuse Law, v1](https://www.preprints.org/manuscript/202612.2413) | 衝突エネルギーの増分に関する先行主張。434 は再取得に不安定さあり | M492 は平均した傾きの別証明と M485 への換算。収束自体は新規扱いしない |

査読済みの背景として Terence Tao, [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8), Forum of Mathematics, Pi 10 (2022) を区別する。発散する任意の関数を使って最小到達値を対数密度1の始点で制御する定理である。各固定整数での収束や上記の条件付き分布はそこから直ちには出ない。今回の上限付き木の比較には原稿・コードの該当箇所を用い、同じ限定条件まで扱った査読済み論文の存在は確認できなかった。網羅性も先取権も保証しない。

## 次の判断

優先する検査は M482 (6) の余分な桁を読む際の総誤差、M485 (4) の優収束、M486 の最小点の重複、M488 (6) の二つの極限の順序、M489 (8) の丸め、M495 の無限周期族の扱い。これらは独立監査前であり、テストや先行稿の存在だけでは成立を認定しない。

完全解決には M496 の左辺の上界か、M494 の有限幅の変化を禁じる一点評価が必要になるのがこの経路の現状である。周期問題は別に残る。平均を精密化しても、それが動く正整数を捉える理由を証明できなければ研究方針を切り替える。
