"""Replay the finite part of the five-shadow notebook by forward iteration."""
def path(s, length):
    x = s
    q = 0
    for _ in range(length):
        q += x % 2
        x = (3*x+1)//2 if x%2 else x//2
    return x, q


def minus_kernel(k):
    if k != 4:
        raise ValueError("only the finite four-extra kernel is audited")
    out = []
    for h in range(1, (5*3**k+2**k-1)//2**k, 2):
        seen = set()
        x, q, l = h, 0, 0
        while x != 5 and x not in seen:
            seen.add(x)
            q += x%2
            x = (3*x-1)//2 if x%2 else x//2
            l += 1
        if x == 5 and q%2 == 0:
            out.append((h,l,q))
    return out


def verify(rows, witness):
    if rows != minus_kernel(4):
        raise ValueError("incomplete negative kernel")
    s,n,y = witness
    if not (0<n<s and s%81==60 and s%64==59 and
            path(s,6)==(y,4) and path(n,12)==(y,8)):
        raise ValueError("invalid positive witness")


if __name__ == "__main__":
    verify([(5,0,0),(9,7,4),(19,5,2)], (1275,1007,1615))
    print("negative kernel and positive witness: verified")
