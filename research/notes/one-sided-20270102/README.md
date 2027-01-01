# M776–803　往復が少ない語の数と、長い谷の列

2027-01-02。基点 [6846d18](https://github.com/fumiki-t/Collatz-conjecture/commit/6846d1864d66c8c47444bcbe374f26ee1cf90f8d)。[前稿](../paired-swings-20270101/README.md)。H72、H133 は OPEN。一般証明案は独立監査前。proves_collatz=false。

奇数から次の奇数へ $2^{v_i}y_{i+1}=3y_i+1$ と進む。$i<j<k$ で $y_j>2y_i,\ y_k<y_i$ となったときに一往復とする。$D$ は閉区間 $[i,k]$ が互いに素な往復の最大数。谷は上昇を始める奇数点を表し、局所最小である必要はない。

## 今回の結果

1. [M776–781](STACK_JA.md)　**全ての正整数から集めた有限語。** $n$ 奇数遷移の全点で最大値が最小値の4倍以内、$D\le d\le n$ とする。$\mathcal Q$ は $\log_2 3$ の連分数の分母の集合。付値語数 $W$ の対数は
   $$
                     \log_2 W\asymp F(n,d+1),\qquad
                     F(n,m)=\min_{q\in\mathcal Q}(n/q+mq).
   $$
   特に $n=q^2,\ d=0$ で $\log_2 W\asymp q$。倍率を2ちょうどに下げると、十分遠い区間の始点で付値語は $n+1$ 種類に限られる。上界では取り出し順で高さを復号し、下界では片側だけ動く帯の両端を選ぶ。初等的な OPEN。M781 の始点下限を下げる版のみ M747 (A) の外部入力を使う。
2. [M782–784](VISITS_JA.md)　**一本の軌道への適用。** 任意の整数区間に相異なる奇数点が多く入るなら、往復数と、大きい増減を集めた総和の少なくとも一方が大きい。例えば非反復軌道で $y_i=i^{a+o(1)}$ なら $[N,2N)$ の往復数は $N/\log N$ の任意の定数倍を最終的に上回る。初等的な OPEN。
3. [M785–789](PIECES_JA.md)　偶奇列を傾き $\log_3 2$ の機械語に分割する最少片数。その最大値にも M776 と同じ次数が現れる。各片の出現頻度の誤差を全語で足し、一様位相からのずれを評価する。M785–787 は OPEN。M788 の一般の法と M789 の長い窓はそれぞれ M775、M772 等に依存する CONDITIONAL。
4. [M790–794](FAST_JA.md)　**速い上昇。** 短縮軌道で対数高さ $R$ から $4.3529R$ 以上に上がるたびに、総アフィン定数項の整数表示に必要な費用を下から抑える。内部の軌道値を仮定せず、表示を途中で切って人工的な正整数を作る。窓ごとの平均比率は別々でよい。M738 の多項式に依拠する OPEN。表示の帯条件は必要。
5. [M795–799](VALLEYS_JA.md)　**短い上昇の後の谷。** 正の原始周期で低い点が多い場合の倍率 $2.8356$ は M667 に依存する CONDITIONAL。相異なる軌道に対する M798–799 では M658 を使い、$O(N^{5.145})$ 以下の点が正割合なら倍率 $2.619$ が使える。指定した固定回数の帰還で出発点を順に一定割合ずつ下回る。M795、M798、M799 の非周期側は OPEN。
6. [M800–803](ORDER_JA.md)　**帰還の回数も無限に増やす。** 任意に指定した増減の順序を正割合の点集合の中に実現する。M800–802 は OPEN。M803 では上の短い上昇の供給を仮定し、下降一回の率を小さくしつつ、最初と最後の谷の比に一定の差を残せる。例えば互いに素な長さ $O((\log N)^2)$ の区間 $\gg N/(\log N)^2$ 個でそれぞれ回数が発散する。M803 の各適用は元の供給条件を引き継ぐ。

## 文献、監査範囲、再現

純粋な回転列には [Liechty–Petersen の Theorem 3 とその参照先](https://arxiv.org/pdf/2107.11515#page=5)、語の出現数には [Fagnot–Vuillon](https://doi.org/10.1016/S0166-218X(01)00247-5) がある。[rStation 84](https://rstation.ai/problems/collatz/papers/84) は一本の機械語との有限一致、[rStation 259 v1](https://rstation.ai/problems/collatz/papers/259/v1) は周期のずれ幅等を扱う。これらの公開稿を外部定理として使っていない。多項式と短い上昇の先行稿は各節に記載した。文献上の優先性は未確定。

再受領した監査報告は [M693–723 の受領記録](../paired-swings-20270101/AUDIT_JA.md) と同じ SHA-256。M713–714 の複数行の判定保留を維持する。M724 以降の外部監査に読み替えない。

リポジトリの根で Bash と Python 3 を使う。

~~~bash
python3 -m pytest -q tests/test_{stack776,pieces785,fast790,valleys795,order800}.py tests/test_{rotation770,affine760,profile765,strips747,pairs751,returns756,peaks755,budget724,path721,rank741,drift729,pressure731,wide735,switch737,occupancy623,cycle635,swings654,moment663}.py
sha256sum --check research/notes/one-sided-20270102/SHA256SUMS
python3 scripts/build_claim_index.py --check
python3 scripts/check_markdown_links.py
python3 scripts/research_health.py --strict
~~~

新規22件、既稿85件、合計107件成功。取り出し順からの番号復元、両向きの移動帯、法の間隔、指定逆順、有限語の機械語判定、回転の全区間誤差、人工的な正整数の全切断、短縮点から奇数への移動、鎖の抽出、両方向の最長部分列を含む。検算は一般の漸近証明の認定ではない。

## What this result does not prove

長い谷の列が何度も出現しても、列の間で出発点が上昇すれば各列の下降率は掛け合わせられない。また、小さい点をほとんど訪れず総定数項にも複雑な表示が必要な逃走は排除できない。非自明周期も非周期逃走も未解決。次に必要なのは、次の列への回復区間で、同一の普通整数の二進・三進条件と上昇幅の双方を制限することである。
