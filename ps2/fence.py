def solve():
   
    n, k = map(int, input().split())        # n = num(planks), k = width of hole
    h = list(map(int, input().split()))     # heights

    # logic
    window_sum = sum(h[:k])
    min_sum = window_sum
    min_i = 0
    for i in range(n-k):
        window_sum = window_sum - h[i] + h[i + k]
        if window_sum < min_sum:
            min_sum = window_sum
            min_i = i + 1 # since i is getting removed
    return min_i + 1

print(solve())
