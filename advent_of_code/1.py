from collections import Counter
a = list(map(int, open(0).read().split()))
top_three = Counter(a).most_common(3)
x = [num for num, freq in top_three]
ans = x[0] * x[1] * x[2]
print(ans)

