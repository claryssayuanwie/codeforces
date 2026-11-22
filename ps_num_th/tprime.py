import math
def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n = int(input())                        # one number:         5
    a = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5
    # check if sqrt(x) is prime -> yes 
    # biggest prime possible: 10**6
    # so params to check p: 10**3
    prime = [True] * (10**6 + 1)
    prime[0] = prime[1] = False
    # reedit list to convert primes true
    for p in range(2, math.isqrt(10**6) + 1):
        if prime[p]:
            for i in range(p * p, 10**6 + 1, p):
                prime[i] = False
    for x in a:
        t = math.isqrt(x)
        if t * t == x and prime[t]:
            print('YES')
        else:
            print('NO')
        
solve()