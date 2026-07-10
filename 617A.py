x = int(input())
if x <= 5:
    ans = 1
if x % 5 == 0:
    ans = x // 5
else:
    ans = x // 5 + 1
print(ans)