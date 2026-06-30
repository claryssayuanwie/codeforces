t = int(input())
for _ in range(t):
    n = int(input()) # towers
    a = list(map(int, input().split())) # heights
    current_min = a[0]
    total = 0
    for x in a:
        current_min = min(current_min, x)
        total += current_min
    print(total)
        