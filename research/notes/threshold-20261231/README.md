# M575–M622　新記録の逆像木と正の周期の奇数幅

2026-12-31。[922b75d](https://github.com/fumiki-t/Collatz-conjecture/commit/922b75da08cd4de0e7aaeda780d5757100c9a5a2) からの続稿。H72、H133 は OPEN。M608–611、M614–616 は外部の解析入力について CONDITIONAL、その他の新しい一般証明案は OPEN。全て独立数学監査前。proves_collatz=false。

[e7006d5](https://github.com/fumiki-t/Collatz-conjecture/commit/e7006d58e4c943ec8945025ae0eadb24b080e655) の後の追加稿 [M621–622](SPREAD_JA.md) は、周期幅に上限を課さず、最小奇数の 2.4 倍と 2.466 倍を超える割合を扱う。M621 は相異なる奇数の有限列にも使える。

## 最初に読む三つの結果

1. [M606](ENTROPY_JA.md) では、仮想的な正の非自明周期の奇数最大値と最小値の比が **3.0408 を超える** ことを全分母で導く。有限範囲は [M248](../ordinary-traces-20261230/CYCLE_JA.md) と [M602](CYCLE_JA.md)、残りは対称積分の符号と [M597](CYCLE_JA.md) の四行の抽出で扱う。さらに [M620](BLOCK_JA.md) で、比が 3.36 以下なら長さ $\lceil m^{0.194}\rceil$ のどの連続奇数区間にも外れ値が一定割合必要となる。
2. [M580–583](ENTRY_JA.md) では $n$ に新記録で達する始点数 $R(n)$ と、その最小 $a(n)$ を比較する。$R(n)=o(n)$ は非周期逃走の不存在と、ある $\epsilon>0$ での $R(n)=O(n^{1-\epsilon})$ は全始点についての最高値の多項式上界と同値。
3. [M586–588](CUT_JA.md) では、各 $x\le X$ の $X$ 超え前の最高値 $P_X(x)$ を計算する。出ない人には軌道全体の最高値を使う。二人が同じ最高値を持つ確率の下極限が0なら非周期逃走はない。計算は $X$ 以下の整数のグラフで完結する。これを0と示す独立の評価は得ていない。

## 論証の地図

| 稿 | 内容 |
|---|---|
| [M575–578](TREE_JA.md) と [計算](records.py) | 記録の漸化式、人数、上がり幅の総和 $I(n)$、大きい木の疎性 |
| [M579–583](ENTRY_JA.md) | 初めて下へ入る指定値とそれまでの上限を同時に守る始点、木の上下界 |
| [M584–589](CUT_JA.md) | 一つの上限で逃走類ごとの密度を読み取る、三つの冪評価の同値性 |
| [M590–596](PHASE_JA.md) と [M612–613](GLOBAL_JA.md) | 第一周波数の平均。M541 の内部計算を残し、M572 の外部大規模計算を外す。倍率 3/2 内の512点でもよい |
| [M597–603](CYCLE_JA.md) | 四行から三行の復元、漸近下極限 3.0501 超、六行による別経路、分母の有限検査 |
| [M604–606](ENTROPY_JA.md) と [M620](BLOCK_JA.md) | 全分母での 3.0408、短い区間で外れ値を許しても残る幅 |
| [M607–611](AREA_JA.md) と [M614–616](SHAPE_JA.md) | 三進モデルへの移行、上限を積分した量の尾、中程度の大きさで条件付けた木の最大の枝 |
| [M617–619](LARGE_JA.md) | 線形規模の木での前記録分布と $R,I$ のみによる密度の復元。外部の尾評価は不要 |
| [先行研究と自己検算](PRIOR_JA.md) | 条件付き入力、既出のアイデア、反例と留保 |

再現はリポジトリルートで行う。

~~~bash
python3 -B research/notes/threshold-20261231/records.py
python3 -B research/notes/ordinary-traces-20261230/check_cyc233.py
python3 -m pytest -q tests/test_records575.py tests/test_phase590.py tests/test_step594.py tests/test_reverse594.py tests/test_cycle597.py tests/test_entropy604.py tests/test_area607*.py tests/test_block620.py tests/test_spread621.py
sha256sum -c research/notes/threshold-20261231/SHA256SUMS
~~~

## 次の課題

M616 で最大の枝を一定回数たどるときの確率法則と、M617 で一本の逃走軌道が強制する形は両立し得る。大きい木の存在を平均的な形だけから排除できない。M588 (16) で別々の木が合流する際に増える組数を、上昇先を共有する算術条件から制限したい。周期側では M620 の三項の一意性をより広い幅で代替できるかが問題となる。

## What this result does not prove

コラッツ予想の肯定・否定のいずれにも達していない。全分母について必要な幅を求めても広い周期が残る。大きな木を検出する有限な式は得たが、その寄与の消失は示していない。
