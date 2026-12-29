# 自己点検と再現手順

2026-12-29。独立査読前。proves_collatz=false。

## 証明の境界

* M140 で入力を $0,\ldots,D-1$ にして剰余0を正の出力上端へ送ると誤る。$t=3,h=0$ では0と8がともに000で出力0と1。$[1,D]$ を採用した。
* 同時刻の同じ値だけでも不十分。1と4はいずれも2手後に1だが奇数手数は1と0である。M141 の $H_t$ による比較では $q_t$ の一致が必要になる。
* M142 の法の深さは $n+p+h$。末尾の奇数手から数える正整数列を逆順に戻し、三進剰余を含めて正順に照合した。F は一様下界であり、平均誤差である J だけから固定 $y=1$ の下界を主張していない。
* M145 では先頭の0の数 $f$ を落とさず、$2^{-f}$ を掛けた同時質量で足す。$m$ 桁に落とすときに残る末尾語は、総数を先に固定せず作った二項部分と組み合わせる。必要な深さの定数は誤差指数に依存する。
* M147 では $V(W)$ が直接抑えるのは大きい相手だけ。小さい相手にはそのまま使えない。有限集合内での順位を数えて両側に戻した。M149 は全ての切断に同じ入力を使うが、相手の共通性は結論に含めない。

## 二通りの照合

$L=18$ の全 $262144$ 語を $(n,C(W)\bmod 3^{n+h})$ で分類した。これとは別に $i=1,\ldots,2^{18}$ について $3^h i$ から18手直接進め、$(q_{18},T^{18})$ で分類した。各行で単独の入力数と最大個数が一致した。閾値は有限表から推定していない。

| $h$ | 本人だけの入力数 | 最大群 |
|---:|---:|---:|
|0|30677|83|
|1|89931|30|
|2|143054|14|
|3|203015|7|
|4|243159|5|
|5|258463|3|
|6|261613|3|

~~~python
from collections import Counter
for h in range(7):
    a, b = Counter(), Counter()
    for w in range(1 << 18):
        x = (w + 1) * 3**h
        n, v, q = w.bit_count(), 0, 0
        while w:
            v = 3*v + (w & -w)
            w &= w-1
        a[n, v % 3**(n+h)] += 1
        for _ in range(18):
            if x % 2:
                x = (3*x+1)//2
                q += 1
            else:
                x //= 2
        b[q, x] += 1
    assert Counter(a.values()) == Counter(b.values())
    print(h, sum(u == 1 for u in b.values()), max(b.values()))
~~~

新規テスト10件。有限群の照合、余り0と符号、同時刻のみの誤り、語の逆順、個数と最長接頭辞、二項分布、$2^m-1,8^m-5,(110|111)^*,(11101)^r(1100)^s$ を含む。

~~~sh
.venv/bin/python -m pytest -q tests/test_counted_peers.py tests/test_critical_prediction.py
sha256sum -c research/notes/counted-peers-20261229/SHA256SUMS
.venv/bin/python scripts/research_health.py --strict
git log -1 --format=%H -- research/notes/counted-peers-20261229/README.md
~~~

## What this result does not prove

同一セッションの自己点検である。外部研究稿の証明全体の独立検査、新たな受理済み計算定理、反例の発見のいずれでもない。
