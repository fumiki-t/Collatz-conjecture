"""Construct targeted examples algebraically. Prints only disposable test data."""
import json


def record(n, m, y):
    v = (y+1)//3**(n+1)
    return [n, m, (2**n)*3*v-1, 2**(n+1)*v-1, y]


def rows():
    for n in (1, 2, 3, 4):
        yield record(n, 0, 2**(3**n))
    for n, m in [(2, 10), (3, 24), (4, 48)]:
        b, t = 2**(3*m+1), 3**(n+1)
        y = b*((9*pow(b, -1, t)) % t)-10
        yield record(n, m, y)


if __name__ == "__main__":
    print(json.dumps(list(rows())))
