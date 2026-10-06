n = int(input())
def rec(n):
    if n <= 1:
        return 1
    return n + rec(n-1)
ans = 0 
for i in range(1, n+1):
    ans += rec(i) 

print(ans)


