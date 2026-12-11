MOD = 10 ** 9 + 7
def totient_sieve(n):
    phi = list(range(n + 1))    
    for p in range(2, n + 1):
        if phi[p] == p:
            for multiple in range(p, n + 1, p):
                phi[multiple] -= phi[multiple] // p # remove the remaining divisible numbers by prime p
    return phi

phi = totient_sieve(5 * 10 ** 6)

def solve():
    n = int(input())
    ans = 0
    for d in range(1, n + 1):
        multiples = n // d
        ans += phi[d] * multiples ** 3
        odd_m = (multiples + 1) // 2
        phi_double = phi[d] if d % 2 == 1 else 2 * phi[d]
        ans += phi_double * odd_m ** 3
    return ans % MOD

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())