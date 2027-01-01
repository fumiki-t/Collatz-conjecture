# M790–794　大きく上がる一窓のアフィン定数項と、表示から復元する整数

2027-01-02。H72、H133。OPEN。一般証明案、独立監査前。proves_collatz=false。

偶数で半減、奇数で $(3x+1)/2$ の写像を使う。$\log=\log_2$、$\alpha=\log 3$。正整数 $x$ から $N$ 手、奇数入力数 $q$ で $y$ に至るとする。
$$
 2^N y=3^q x+C,\qquad \mu=q/N,\qquad
 \gamma=\alpha\mu-1,\qquad R=\log x,\qquad A=4.3529.
$$

**主張。** $\log y\ge A R$ の一窓について、総定数項 $C$ に次の表示を任意に選ぶ。
$$
 BC=\sum_i c_i 2^{u_i}3^{q-\nu_i},\qquad
 1\le B\le2^E,\qquad \sum_i|c_i|\le 2^E,\qquad
 0\le u_i\le N,\qquad |\nu_i-\mu u_i|\le E.                       \tag{1}
$$
$E\ge1,B,c_i,u_i,\nu_i$ は整数。符号は自由、$\nu_i$ は $[0,q]$ の外でもよい。全 $u_i$ が長さ $E$ の閉区間 $k$ 個で覆えるとする。絶対定数があって
$$
                          \boxed{R\ll E\,30^k.}                       \tag{2}
$$
係数絶対値和の条件以外に項数条件を置かず、同じ区間の多数の項は一まとめに数える。$\gamma\to0$、$R/E\to\infty$ ではさらに $k/\log(R/E)\to\infty$。中間の真の軌道の高さや累積奇数数の条件は使わない。

**先行稿との関係。** 多項式の部分は [M738](../height-variation-20270101/SWITCH_JA.md) と、その基になった [plasma-ai/collatz L15467](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers.md) を用いる。係数の記録更新を目的としない。[M760](../paired-swings-20270101/AFFINE_JA.md) の符号付き表示には固定項数や全点の高さに対する別の条件がある。ここでは (1) の帯条件を課し、総定数項だけから小窓用の整数を復元する。部分空間定理は使わない。文献上の優先性は未確認。

## M790　表示の途中で切る

$R/E\to\infty$ としてよい。$T_i=c_i2^{u_i}3^{-\nu_i}$ と置くと
$$
               2^N3^{-q}By=Bx+\sum_i T_i .
$$
$\sum_i |T_i|\le 2^{(1+\alpha)E}\max(1,2^{-\gamma N})$ なので、$\gamma\le0$ なら $y\le x+2^{(1+\alpha)E}$ となり矛盾。従って $\gamma>0$ で
$$
          \log y=R+\gamma N+o(1),\qquad \gamma N\ge (A-1)R-o(1).
$$
任意の整数 $0\le a\le N$ で
$$
 U_a=Bx+\sum_{u_i<a}T_i,\qquad
 z_a=2^{-a}3^{\lfloor\mu a\rfloor+E}U_a .
$$
$U_a$ の2進付値は全和と残りの項から $a$ 以上。前半の3冪分母は定義の倍率で払える。従って $z_a$ は正整数で
$$
                    \log z_a=R+\gamma a+O(E).                       \tag{3}
$$
正値性は任意の部分和に対する $U_a=Bx+O(2^{(1+\alpha)E})$ による。一般にこの整数は真の時刻 $a$ の値とは違う。

$[a,b)$ 内に指数 $u_i$ がなければ $U_a=U_b$ だから $2^{b-a}\mid z_a$。被覆を整数点に制限すると高々 $k(E+1)$ 点、残る空白は高々 $k+1$ 区間であり
$$
       N\le k(E+1)+(k+1)(R+\gamma N+O(E)),\qquad
                         k+1\gg 1/\gamma.                           \tag{4}
$$
最後は $\gamma N\gg R$ から従う。

一般の $[a,b)$ では
$$
 z_a+\sum_{a\le u_i<b} c_i2^{u_i-a}
               3^{-(\nu_i-\lfloor\mu a\rfloor-E)}
       = 2^{-a}3^{\lfloor\mu a\rfloor+E}U_b .                        \tag{5}
$$
右辺は $z_a(1+o(1))$、その2進付値は $b-a$ 以上。新しい指数対のずれは $2E+1$ 以下。このため、(1) の表示を小窓ごとに作り直す必要がない。

## M791　合同式に対する多項式評価

(5) の窓の長さを $n$、$z=z_a$、窓内の指数を覆うのに使った元の区間数を $j$ とする。次は M738 の (S11)、(S14) の適用形である。

* $\gamma\to\gamma_0>0$ のとき、
  $$
          n/(E\,30^j)\to\infty
     \quad\Longrightarrow\quad
          \liminf (\log z)/n\ge0.29825\,\gamma_0 .                 \tag{6}
  $$
* $\gamma\to0^+$ のとき $Q=\lceil\gamma^{-1}\log(1/\gamma)\rceil$ として
  $$
          \gamma n/(E Q^j)\to\infty
      \quad\Longrightarrow\quad
          \liminf (\log z)/n\ge1/2 .                              \tag{7}
  $$

**入力の照合。** (6) では $Q=30$。いずれの場合も左辺の仮定により $M=\lfloor\sqrt{\gamma n/(E Q^j)}\rfloor\to\infty$。各被覆区間に一つずつ窓内の代表指数 $t$ を取り、$iMt/n$ の小数部分ベクトルを $0\le i\le Q^j$ で辺長 $1/Q$ の箱に入れる。二つの差から $M\le m\le M Q^j$、$\|mt/n\|\le1/Q$ を全代表で得る。空の場合は $m=M$。$h=n/m$ とすると $E=o(\gamma h)$。

(5) の各項を $c_i 2^{t_i}3^{-w_i}$ と書く。$0\le l_i\le m$ の整数で
$$
 |r_i|=|t_i-\lfloor hl_i\rfloor|\le D=\lceil h/Q+E+2\rceil,\qquad
 s_i=w_i-\lfloor\mu hl_i\rfloor=\mu r_i+O(E),\qquad
 |s_i|\le D'=\lceil\mu D+2E+4\rceil .
$$
$C_0=2^D3^{D'}$、$Z=C_0 z$、$S(X)=C_0\sum c_i2^{t_i}3^{-w_i}X^{l_i}$、$V=Z+S(1)$ とする。$v_2(V)\ge n$、$V/Z\to1$、$V\ge1$、$\log Z=\log z+O(h)$。基底 $W_l X^l$、$W_l=2^{\lfloor hl\rfloor}3^{-\lfloor\mu hl\rfloor}$ において、各項の係数は整数 $c_i2^{D+r_i}3^{D'-s_i}$。係数絶対値和は
$$
   \le 2^{\beta h+O(E)},\qquad \beta=2(1+\gamma)/Q ,
$$
である。実際、$D+r_i+\alpha(D'-s_i)\le (2+\gamma)D-\gamma r_i+O(E)$。ここで $\sum |c_i|$ の仮定を使うので、$jE$ や項数の追加費用はいらない。

以上で M738 の (S8)–(S9) がそろった。以後は同稿の一次・二次の多項式をそのまま用いる。(6) では $\lambda=\lim (\log z)/n$ が有限の部分列だけ扱えばよい。$\log V=(\lambda+o(1))n$、$V\ge1$ であり、(S10) から (S13) までの非消滅の議論に十分である。(7) では $\beta=o(\gamma)$、$E=o(\gamma h)$ なので、(S14) の一次の証明で自由桁を $2^{\gamma h/2}$ まで取り、任意の $1/2<r<1-\lambda$ で同じ矛盾を得る。いずれも $m\to\infty$ が必要で、$m$ の有界な場合を使っていない。

## M792　臨界で窓を細分し、一窓の (2) を得る

まず $\gamma\to0^+$、$L=\log(R/E)\to\infty$ とする。$\log(1/\gamma)=o(L)$ なら
$$
              \boxed{\displaystyle
     \liminf \frac{\gamma k\log(1/\gamma)}{L}\ge\frac{\ln A}{2}.}      \tag{8}
$$
$A'<A$、$A'>1$ と $c>2$ を固定する。$a=0$ から順に、$R+\gamma a\le A'R$ の限り、長さ $n=\lceil c(R+\gamma a)\rceil$ の窓を採用し、次の開始を $a+n+E+1$ にする。$\gamma N\ge(A-1)R-o(1)$ と $\gamma\to0$ から各窓は終点までに収まる。$R+\gamma a$ の一回の増加比は一様に $1+(c+o(1))\gamma$。窓数は $(\ln A'+o(1))/(c\gamma)$、元の被覆区間は二窓には使われない。

各窓で (3) より $(\log z_a)/n\to1/c<1/2$。従って (7) の左の商は全窓で一様有界である。そうでなければ発散する窓の列を取れる。ゆえに
$$
            j\ge\frac{L-\log(1/\gamma)-O(1)}{\log Q}
                =(1-o(1))\frac{L}{\log(1/\gamma)} .
$$
足し合わせ、$A'\uparrow A$、$c\downarrow2$ とすると (8) が従う。特に $k/L\to\infty$。この最後の結論は $\log(1/\gamma)=o(L)$ の仮定を外しても成り立つ。実際 $k=O(L)$ となる部分列があれば (4) により $\log(1/\gamma)=O(\log L)$ なので (8) に矛盾する。

(2) に反する列で $R/(E\,30^k)\to\infty$ とする。$k=O(L)$ なので上記から、部分列を取り $\gamma\to\gamma_0>0$ としてよい。全窓 $[0,N)$ に (6) を用いる。$u_i=N$ の項を外しても (5) が成り立つ。$N\gg R$、$\log z_0=R+O(E)$ なので
$$
  0.29825\,\gamma_0\le\liminf (\log z_0)/N
      \le\limsup (\log z_0)/N\le\gamma_0/(A-1).
$$
$1/(A-1)<0.29825$ に反する。これで一様な (2) を得た。

## M793　固定整数からの上昇で足す

$x_0\ge2$ を固定し、有限の軌道の最高対数高さを $H=\max_t\log x_t$ とする。$R_0=\log x_0$ から、前回の対数高さの $A$ 倍以上に初到達するたび実際の高さを $R_{i+1}$ とする。完了した上昇の個数を $m$ として、各区間ごとに (1) の表示を自由に選ぶ。すると
$$
    \boxed{\displaystyle
     \sum_{i<m}(k_i+\log_{30} E_i)
       \ge 0.04802\,(\log H)^2-O_{x_0}(1+\log H).}                  \tag{9}
$$
実際、各手の増加は1以下なので $A R_i\le R_{i+1}\le A R_i+1$、$R_m\le H<A R_m$。従って $R_i\asymp_{x_0} A^i$、$m=(\log H)/\log A+O_{x_0}(1)$。(2) の対数を足せば二次の係数は $1/(2\log A\log30)>0.04802$。整数比較 $43529^{869}<2^{1844}10000^{869}$、$30^{827}<2^{4058}$ で確認できる。$x_0=1$ は高さが有界なので除いた。$\limsup_t (\log x_t)/t>0$ ならその部分列では $\log H=\log t+O(1)$ である。

## M794　切れ目だけで調べる十分条件

一つの上昇を $p$ 片に分ける。切れ目を $t_0=0<\cdots<t_p=N$、そこまでの奇数数を $Q_j$ とする。各片 $j=1,\ldots,p$ のアフィン写像が整数 $a_j,b_j$ に対し $a_j/D$ を $b_j/D$ に移すとする。共通の正整数分母 $D$ を使い
$$
        D,|a_j|,|b_j|\le2^d,\qquad |Q_j-\mu t_j|\le e .
$$
切れ目で参照値を替えてよい。$d,e$ は非負整数とする。反復のアフィン式から
$$
  DC=-3^q a_1+
       \sum_{j=1}^{p-1} 2^{t_j}3^{q-Q_j}(b_j-a_{j+1})+2^N b_p .
$$
従って $E=\max(1,e,d+\lceil\log(2p)\rceil)$、$k\le p+1$ で (1) を使える。片内での比率条件や周期性を確かめずに適用できる。

各片が周期 $b$ 以下の語の一部なら、[M737](../height-variation-20270101/SWITCH_JA.md) の有理固定点を使って $d\le\lceil\alpha b p\rceil$ とできる。実際、各分母を掛け合わせ、個々の分子を他の全分母で拡大すればよい。例えば上昇ごとに異なる比率を許し、各々の切れ目で $e\le C b p$、$b,C$ 固定なら、(9) は
$$
       \sum_{i<m}p_i\ge0.04802\,(\log H)^2
                    -O_{x_0,b,C}(\log H\log\log H)
$$
を与える。左辺が $(\log H)^2$ 以下の場合だけ各 $\log E_i=O_{b,C}(\log\log H)$ とすればよい。上昇を切る際の追加片は全体で $O_{x_0}(\log H)$ 個。全軌道に対する一つの平均比率からのずれは課していない。

## What this result does not prove

(1) の帯条件を落とした下界ではない。通常の全奇数位置での展開は常にあるが、多くの区間や大きな $E$ を必要とし得る。人工的な $z_a$ が実際のパリティ語を持つことを主張していない。(9) を満たすほど複雑な高速軌道や、正の非自明周期の排除には届かない。有限検算は漸近論証の独立監査を代替しない。
