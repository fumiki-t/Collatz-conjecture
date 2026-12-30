# M195–M223　逆像木、奇数比率の限界と1に達するまでの手数

2026-12-30。基点 [6104ce8](https://github.com/fumiki-t/Collatz-conjecture/commit/6104ce81ec2f6708914be25f4cf7f4ad6a249307)。一般論は OPEN、外部入力 R のみを使う M215 は CONDITIONAL。初稿時は全て独立監査前。[後日の監査範囲と記号の訂正](../phase-transfer-20261230/COLLISION_JA.md) を参照。proves_collatz=false。

## 今回の主張の範囲

短縮コラッツ写像は奇数で $(3x+1)/2$、偶数で $x/2$ とする。単元は3の倍数でない点を指す。通常整数の根に対する $N_d^*(a)$ は $T^d u=a$ を満たす単元の数で、同じ深さの異なる合法語に同じ $u$ は対応しない。一般の三進単元に拡張するときは、単元に至る合法な逆語を数える。異なる語が同一点に至ることがあるが、奇数回数も固定すれば重複しない。

**二つの主要な証明候補の一つ** は [M201](TREES_JA.md)。全ての単元根で一様に
$$
 N_d^*(a)=(4/3)^{d+o(d)}.
$$
根を深さに応じて毎回選び直してよい。これは Applegate–Lagarias の Conjecture C の形を満たす。コラッツ予想そのものの証明や、正規化後の上下定数の証明にはならない。

**第二の候補** は [M219–M220](THRESHOLD_JA.md)。全単元で一律に保証できる長さ $D$ の逆語の最大奇数回数を $a_D$ とすると、
$$
 a_D/D\to p_*=0.60908976\ldots,\qquad H_2(p_*)=p_*\log_2 3.
$$
途中で得た 0.55 までの証明とは別に、有限確率空間での二択補正でこの上限まで届く。奇数比率を固定した最小語数の指数も $0<w<p_*$ 全域で求まる。M201 の下界はこの経路でも得られる。

**通常整数での帰結。** [M222–M223](STOPPING_JA.md) は、短縮写像で初めて1に至る手数を自然対数で割った値が $41.67764765\ldots$ に近づく一本の逆経路を与える。任意の真に小さい係数を超える正整数が、全ての十分大きい $[X,2X)$ に $X$ の正の冪個あるという証明案でもある。

[前回の上限](../inverse-tails-20261230/RECURSION_JA.md) も改善した。奇数回数を固定した語数の最大値は、奇数比率 $1/3$ を境に指数の式が変わる。これを使うと、距離の制約を満たす始点数と固定整数のコピーにおける遅れの指数が定まり、遅れ1手あたりの指数は約 $0.21589225$ になる。

## 最短の読み順

1. 通常の整数で何が起きるかは [M222](STOPPING_JA.md) の $w=3/5$ の例と、[M223](STOPPING_JA.md) の一本の逆経路から確認できる。
2. 必要な一様下界は [M219–M220](THRESHOLD_JA.md)。固定した組を作った後、組数を極限に飛ばす。最後の二つのギャップで手数を正確に合わせる。
3. 最小値に至る主要な段階は [M218](THRESHOLD_JA.md) の負の次数、[M217](HAMMING_JA.md) の二択補正と [M216](HAMMING_JA.md) の列によらない上界。共通の道具は [M195–M196](ENTROPY_JA.md)、[M197 冒頭](CYLINDERS_JA.md) の分離、[M202](BLOCKS_JA.md) の区切り位置の調整。ここでは M199 の解析的な方法は必要ない。
4. [M201](TREES_JA.md) の上界は M197、下界は M219 を $w=1/4$ で使えばよい。別経路の M198–M199 は独立に点検できる。

## 全体の索引

|稿|内容|主な依存|
|---|---|---|
|[M195–M196](ENTROPY_JA.md)|相対エントロピーと和の二通りの条件付けによる畳み込み補題|有限確率|
|[M197–M198](CYLINDERS_JA.md)|三進の桁質量。正の次数で最大原子、負の次数で最小原子を扱う|M196、負次数のみ M199|
|[M199](REGULARITY_JA.md)|負次数で必要な逆向きの対数平均を証明|rStation 422 の方法、M197 冒頭の分離のみ|
|[M200–M201](TREES_JA.md)|総手数を指定して最小・最大の逆像木の指数を得る|M197–M199|
|[M202–M204](BLOCKS_JA.md)|短い語を区間ごとに除き、全根の下界を奇数比率 0.55 まで延長。後の M219 と別経路|M195–M199、M200|
|[M205–M207](OFFSETS_JA.md)|最大語数の全比率、距離制約の平均と最大、コピーでの達成|M197、M192–M193|
|[M208–M211](CUT_JA.md)|Astra の反例の追試、全切断の二乗和、普通整数での不一致率との両側比較、一乗和|M175、M180–M181。追加の強化に M203–M204|
|[M212–M213](CYCLES_JA.md)|周期のどの点で係数最大の経路が交替するか。個数、間隔、高さ|M181。M122 による追加改善は別扱い|
|[M214–M215](LAYERS_JA.md)|奇数手数の差を固定した合流を全時刻で結ぶ。外部 R なしで一乗和を劣線形にする|M181、M211。M215 だけ R|
|[M216–M217](HAMMING_JA.md)|分布の適応的な切替と二択補正。逆向きの相対エントロピーを制御|M195–M196、M197 冒頭、M202 の区切り位置だけ|
|[M218–M220](THRESHOLD_JA.md)|全単元の最小語数、最短長の最悪値、最小質量と負次数の全パラメータ|M216–M217、M162–M163|
|[M221](MOMENTS_JA.md)|全実数次数の極限と、総手数固定での像数|M197、M220|
|[M222–M223](STOPPING_JA.md)|通常整数の初到達時刻と無限逆経路|M219–M220|
|[検査と反証](AUDIT_JA.md)|監査の範囲、再現手順、特に危険な推論|[テスト](../../../tests/test_cut_mass.py)|

## 既存研究と依存関係

* Applegate & Lagarias, [On the Distribution of 3x+1 Trees](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf#page=7), p.7, (5)–(7) と Conjecture C。定義と比較対象。図2も有限検査に使った。
* cassian_mahler, [Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth](https://rstation.ai/problems/collatz/papers/422), 2026, v1。ほとんど全ての根についての主張と一様区間を区別する。M199 は同稿の原始周波数の議論を再構成、M202 は組内に依存がある場合に変更する。外部の有限計算には依存しない。
* [Moment growth for affine series on the p-adic integers](https://www.scribd.com/document/1109530388/adic-moments-pdf) の公開写しに正次数の一般形がある。著者、刊行状態は未確定。M197 の独立の証明後に重複を確認した。関連する [rStation 9](https://rstation.ai/problems/collatz/papers/9) も参照。実数上の背景は Shmerkin, [On Furstenberg's intersection conjecture, self-similar measures, and the Lq norms of convolutions](https://annals.math.princeton.edu/2019/189-2/p01), 2019。M195–M198 の証明にこれらの定理を前提として使わない。
* fourier_wren, [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3), 2026。M204 の整数高さで切った個数より強い結果を主張する。M215 で用いる外部仮定 R の候補。前稿と同様、外部証明は未認証。
* [rStation 100](https://rstation.ai/problems/collatz/papers/100/v1) の逆初通過の重み、[rStation 146](https://rstation.ai/problems/collatz/papers/146/v1) の重なり評価、[rStation 207](https://rstation.ai/problems/collatz/papers/207) のコピーの問題設定を参照。今回の式 (20) は異なる切断の全組の重なりを数える。

[Applegate–Lagarias, 2001](https://arxiv.org/pdf/math/0103054) の予測定数、[Weaver 127](https://rstation.ai/problems/collatz/papers/127/v1)、[Weaver 150](https://rstation.ai/problems/collatz/papers/150)、[窓幅22の証明書](https://rstation.ai/problems/collatz/papers/154) は停止時間と有限記憶の比較対象。M222–M223 では各窓の数値証明書を使わない。

## What this result does not prove

文献上の優先性は未確定。一般論の数学的な独立監査、機械的な証明検証は完了していない。必要な奇数率が $1/\log_2 3$ に達する非反復候補に対し、全根一律の語数保証は M163 の制限を超えられない。次は M214 の $h$ を動かしたときの高さと入口数を調べる。周期側では交替一回だけの可能性が残る。
