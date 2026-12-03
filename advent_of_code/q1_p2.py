from collections import Counter
a = list(map(int, open(0).read().split()))
low_three = Counter(a).most_common()[:-4:-1]
x = [num for num, freq in low_three]
ans = x[0] * x[1] * x[2]
print(ans)

