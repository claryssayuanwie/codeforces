def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n = int(input())                        # one number:         5

    # replace with logic
    total = n * (n + 1) * (n + 2) // 6
    ans = total % 998244353
    return ans
print(solve())