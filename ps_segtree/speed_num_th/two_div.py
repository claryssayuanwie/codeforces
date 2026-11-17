import math

def solve():
    # task: find divisors
    # valid if | ai 
    # --- input: keep what the problem needs, delete the rest ---
    n = int(input())                        # one number:         5
    a = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5

    def sieve(n):
        prime = [True] * (n + 1)
        p = 2
        
        while p * p <= n:
            if prime[p]:
                for i in range(p * p, n + 1, p):
                    prime[i] = False
            p += 1

        res = []
        for p in range(2, n + 1):
            if prime[p]:
                res.append(p)
        return res

   
    # replace with logic
    for i in a:
        if sieve(a[i]):
            print(ans)
            print(ans)
        if a[]


    ans = 0
    return ans

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())