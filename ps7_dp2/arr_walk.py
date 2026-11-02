def solve():
   
    n, k, z = map(int, input().split())        # few named numbers:  5 3
    a = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5

    # replace with logic
    score = a[0]
    prefix = [score]
    ans = 0
    best_pair = 0
    best_pairs = [best_pair]

    for i in range(k + 1):
        if i > 0: # since we alr counted a[0]
            score += a[i]
            prefix.append(score)
            best_pair = max(best_pair, a[i] + a[i-1])
            best_pairs.append(best_pair)
    for left in range(z + 1):
        r_remaining = k - 2*left
        if r_remaining >= 1:
            total = prefix[r_remaining] + left*best_pairs[r_remaining]
            ans = max(total, ans)

        if left > 0 and r_remaining >= 0:
            total = (prefix[r_remaining + 1] + (left -1) * best_pairs[r_remaining + 1] + a[r_remaining])
            ans = max(total, ans)

    return ans


t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())