"""Construct a positive competitor entering the switched endpoint on an odd step."""
def witness(m):
    if not isinstance(m, int) or m < 1:
        raise ValueError("positive repetition count required")
    h, length = 2, 0
    for _ in range(2*m-1):
        a = next(a for a in range(4) if (2**(a+1)*h+1)%3==0
                 and (2**(a+1)*h+1)%9!=0)
        h = (2**(a+1)*h+1)//3
        length += a+1
    r = 0
    while 2**(length+r) >= 8**m * 3**r:
        r += 1
    mod = 3**r
    t = ((h-1)*pow(2**length,-1,mod))%mod if r else 0
    if t%2==0:
        t += mod
    # Make the strict leading-coefficient win literal, using exact inequalities.
    while True:
        s = 8**m*t-5
        n = (2**r*(2**length*t-h+1))//mod-1
        if 0<n<s:
            return m,s,n,2*m+r,length+r+1
        t += 2*mod


if __name__=="__main__":
    print(*witness(10))
