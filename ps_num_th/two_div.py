from math import isqrt
from array import array

def leastPrimeFactor(n):
    lpf = array('I', range(n + 1))  # assume all numbers are prime

    for i in range(2, isqrt(n) + 1):
        if lpf[i] == i:  # if prime
            for j in range(i * i, n + 1, i):
                if lpf[j] == j:  # no smaller factor assigned
                    lpf[j] = i  # save smallest prime factor

    return lpf

n = int(input())
a = list(map(int, input().split()))
lpf = leastPrimeFactor(max(a))

d1, d2 = [], []

for x in a:
    p = lpf[x]  # Get smallest prime factor

    while x % p == 0:
        x //= p  # remove all factors of p

    if x == 1:  # no other prime factor
        d1.append(-1)
        d2.append(-1)
    else:
        d1.append(p)  # smallest prime factor
        d2.append(x)  # remaining factors

print(*d1)
print(*d2)