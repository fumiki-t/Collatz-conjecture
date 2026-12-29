# M224–M232　小さい整数が先に到達する頻度と、全時刻での合計

2026-12-30。[0c4de09](https://github.com/fumiki-t/Collatz-conjecture/commit/0c4de09fa8ccd9e6824afae9250dc013817b281b) からの続稿。各主張 OPEN。一般証明は独立監査前、proves_collatz=false。以前の条件付き主張の登録状態は据え置く。

## 調べた対象

固定した正整数 $b_0$ に対して $Y_m=b_0+2^m$ は、$b_0$ の最初の $m$ 手の奇偶を再現する。$D_{m,H}$ は $Y_m$ より小さく、短縮コラッツ写像で $H$ 手以内に $Y_m$ に着く正整数の個数。さらに $T^m Y_m$ まで進めて、合計 $m+H$ 手以内に着く小さい整数の個数が $V_{m,H}$ である。後者については $b_0$ に反復がないと仮定する。前者にはこの仮定を使わない。

$m\ge2H+3$ の連続する $2\cdot3^{H-1}$ 個の中から一様に選ぶ。$Z_H$ は上記のいずれか。このとき次を示す証明案を得た。

* $\mathbb E Z_H^s$ は $0<s<2$ で一様有界、$s=2$ で手数 $H$ に比例し、$s>2$ で指数増加する。各次数の指数は [M226](RATES_JA.md) の (6)。
* $K$ 個以上になる確率は $K^{-2}$ の定数倍の範囲となる。ただし $\log_2 K\le u_0 H+O(\sqrt H)$、$u_0=0.09883723\ldots$。これを超えたときに何が起こるかは [M232](WINDOW_JA.md) の (12) が与える。さらに離れた $K=2^{uH}$ の確率の指数は [M228](RATES_JA.md) の (9) が与える（$0<u<0.21589225\ldots$、上端の正確な定義は同稿）。
* 別の検査で、固定整数の各時刻における最大係数を改善する逆語の数を、時刻をまたいで先に足しても二乗未満の平均が有限。異なる時刻の摂動の依存は任意でよい。[M225](PASSAGE_JA.md) の (5) を参照。異なる時刻の変化した根が実際に同じ正整数から来ることを仮定しない。

## 検証の順序

1. [M224–M225](PASSAGE_JA.md) は [M197](../cut-mass-20261230/CYLINDERS_JA.md) と [M181](../inverse-tails-20261230/FIXED_JA.md) を使う。特に初通過での始点の幅 (3) は初等的。条件付けるのは必要な低位桁だけである。
2. [M226–M228](RATES_JA.md) の指数と二乗の線形下界は密度入力 (W) を使わない。M227 の下界では異なる最大値の帯を重ねずに数える。M226 の高次の下界は先頭語の合法集合が重なっても成り立つ。
3. [M229–M230](MIXING_JA.md) は幾何分布 $2^{-e}$ に限った一桁の混合の証明と、Weaver の (W) の再導出。法3の二乗偏差の積と、整数の商の情報量から始める。この経路は [M199](../cut-mass-20261230/REGULARITY_JA.md) の結論に依存しない。
4. [M231–M232](WINDOW_JA.md) は M230 から [M186](../inverse-tails-20261230/COUNT_JA.md) の (7) を経由する。前半を奇数確率 $3/4$、後半を公平な歩行で数え、両者の所要時間の和が境目を決める。M225 の弱二乗版もこの経路で一根の仮定を満たす。

## 先行研究と限界

[Weaver 207](https://rstation.ai/problems/collatz/papers/207) の訪問者問題、[Weaver 146, §§2–6](https://rstation.ai/problems/collatz/papers/146/v1) の高さを制限した密度と停止法、[cassian_mahler 422](https://rstation.ai/problems/collatz/papers/422) の条件付きエネルギーを参照した。特に (W) の結果と M230 の方法の由来は同稿に明記した。既存の密度評価や逆二乗の発想に優先性を主張しない。新規性の確定はしていない。

[検算コード](../../../tests/test_visitor_moments.py) を使った。初回は M225 の重複例が出なかったので、入口の範囲をしきい値の3倍から6倍に広げて、実際の同時合法例で比較した。8件成功。ほかに一周期の実整数、固定した一語の後の上位桁、前後半の数え上げ、初通過での測度変更、三点の畳み込み、幾何分布の桁、異なる停止長の重なりを有限検査した。いずれも極限の証明を機械的に検証するものではない。

~~~bash
python -m pytest -q tests/test_visitor_moments.py
sha256sum -c research/notes/visitor-moments-20261230/SHA256SUMS
python scripts/build_claim_index.py --check
python scripts/check_markdown_links.py
python scripts/research_health.py --strict
~~~

## What this result does not prove

全時刻の比較に同じ三進乱数を用いることと、全時刻を同じ普通整数からの前進軌道として接続することには差がある。標本区間が一周期未満のときの同様の主張、特定の $m$ での下界、反復のない正整数の排除、非自明周期の排除はいずれも得ていない。
