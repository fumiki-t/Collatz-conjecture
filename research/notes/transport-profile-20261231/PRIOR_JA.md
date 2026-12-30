# 先行研究との照合　単一の奇数回数に限る検査

2026-12-31。論文、公開原稿、公開コードの定理文と証明箇所を区別して照合した。GitHub と rStation の稿は査読済みの定理として採用しない。文献上の優先性は判定保留。ここで扱った比較先のほかに [前回の文献表](../adjacent-labels-20261231/PRIOR_JA.md) がある。

## 既出部分と今回の比較単位

- [Tao, Forum of Mathematics, Pi 10 (2022), e12](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F) と [著者版 Prop. 1.14](https://arxiv.org/pdf/1909.03562#page=11) は逆アフィン項の上位桁での混合を与える。M498 に必要なものは総手数を保持して各総手数で絶対値を取る版である。本稿は [M233](../ordinary-traces-20261230/JOINT_JA.md) の内部経路を用いる。その強化方向の先行例には [Weaver–Wren 48](https://rstation.ai/problems/collatz/papers/48) がある。
- [Freund, ONECLOCK (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/ONECLOCK.md#L17-L45) と [plasma-ai, One signed sum](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/inverse_mass.tex#L2548-L2596) は全始点を逆数で重み付けした末端の偶奇で予想を判定する。符号は本稿と逆。従って M305–307 の基本判定と重複する。[Freund, HARDY](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/HARDY.md#L3-L29) にも一変数の質量差がある。
- [Weaver 176, §5.1, Theorem 3](https://rstation.ai/problems/collatz/papers/176) は三進代表を使う逆数モーメント、固定した傾斜のほか $1+\xi/n$ も扱う。傾斜幅を $1/n$ にしただけでは新規な結論を主張できない。[Valbuena の原稿](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex#L2238-L2332) には帰還点を外した二乗和と、固定した単元からの逃走軌道に沿う下界がある。M493–497 の評価に際しても考慮する。
- [plasma-ai の質量差の分解](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/inverse_mass.tex#L28-L222)、[合流類・位相・流束の式](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/inverse_mass.tex#L358-L450)、[絶対値和の極限](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/inverse_mass.tex#L483-L600) は M498–502 の直接の比較先。$w_C=\kappa d(C)$、分解そのもの、位相をそろえて足す方法に優先性を主張しない。
- [同稿の初到達の二変数係数](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L1241-L1325) と [奇数出発・総手数の畳み込み](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/odd_first_visits.tex#L718-L775) には総手数を残す先例がある。[移動する終点の一様比較](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/odd_first_visits.tex#L580-L629) は M494 の極限や M512 の一様収束をも含む形である。M512 では誤差を指定点の質量不足で評価した。
- [同稿の occupation theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/odd_first_visits.tex#L1038-L1064) は平均する集合の歩行訪問量が大きくなるという仮定がある。一点に制限した式にこの定理を直接使えない。M516–517 の非中央の切断規模は [同稿の公平歩行との結合](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/fair_walk_coupling.tex#L52-L84) でも得られる範囲である。

## 残すべき比較点

1. M500 は $n$ を固定して、全到達の終点と総手数を同時に絶対値和で扱う。M515 は全時刻の隣接差まで残す。
2. M502–508 では奇数始点かつ $q_s=n$ の一つの整数値だけを選び、時間で割らずに次の偶奇の和の極限を得る。全ての奇数回数を足した平均だけからこの結論は出ない。
3. 最も優先する照合対象は M518–520。時刻、奇数回数を全く変えず、初期値だけを $2^s3^{-n}$ で切る。切断による補正、無限個の類、臨界位置での逃走者に関する議論が必要である。

上記の3点、特に3と同じ式を照合先からは特定できなかった。全文献に対する不存在の証明ではない。

## What this result does not prove

先行稿を再ビルドしたり全件を独立に証明認定したりしていない。正しさと優先性を区別し、照合未了の箇所を新規と断定しない。
