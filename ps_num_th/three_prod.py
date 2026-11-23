import math

t = int(input())
for _ in range(t):
    n = int(input())
    # loop 1: find the smallest divisor a >= 2 of n. if x = isqrt(n), then x*x <= n. n is the max limit.
    for a in range(2, math.isqrt(n) + 1): 
        if n % a == 0: # a | n
            break # found a divisor, stop looking, move to k = bc
    else:
        print("NO")
        continue # no divisor found, skip test case, move to next n
    k = n // a # k = n / a (int) = bc
    #loop 2: a < b < c, max possible primes to check. b | k
    for b in range(a + 1, math.isqrt(k) + 1): # b | k
        if k % b == 0:
            c = k // b # bc = k, then c = k // b
            if b < c: # check if distinct and b < c
                print("YES")
                print(a, b, c)
                break # stop 
    else:
        print("NO") # no valid b -> no c too


