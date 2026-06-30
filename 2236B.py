from collections import defaultdict
t = int(input())
for _ in range(t):
    n, k = list(map(int, input().split()))
    s = input()
    groups = defaultdict(int)
    # 0's don't need to be flipped, so check s[i] == '1'
    for i in range(n):
        if s[i] == '1':
            groups[i % k] += 1
    if all(v % 2 == 0 for v in groups.values()):
        print("YES")
    else:
        print("NO")