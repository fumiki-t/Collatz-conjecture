"""Constants for M639. Import only the certified log routine in the same folder."""
from test_cycle635 import F, lg


def test_local():
    alpha=lg(3)
    for beta,A,h,l in [(F('.194'),F('3.05'),1200,-240),
                       (F('.194'),F('3.10'),5000,-122),
                       (F('.194'),F('3.114'),11000,290),
                       (F('.196'),F('3.14'),25000,-163),
                       (1/F('5.091'),F('3.15'),10**6,-1746)]:
        loss=(lg(h)+F('1.45'))/h
        assert beta*alpha-loss>F('.297')
        assert 6*201**3*F('.016')<2**20
        assert 3*2**23-20>15*10**6*alpha
        for p in (alpha-1-F(2,10**12),alpha-1+F(2,10**12)):
            lam=(p*l)%1
            assert abs(l*alpha - round(l*alpha))>F('.1')
            assert p<lam<F('.65548')
            assert lg(A)-1+F(2,10**9)+F(1,2**20)<lam
            V=lam+F(abs(l),15*10**6)
            assert V<F('.656')
            for j,a,b in [(2,F('.90933'),F('2.13325')),(3,F('1.48032'),F('2.44195'))]:
                assert j*(beta*alpha-loss)-a*(2*p-V)-b*(V-p)>F('.000060')


if __name__=='__main__':
    test_local()
    print('test_local OK')
