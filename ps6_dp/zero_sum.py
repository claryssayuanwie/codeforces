def solve():
    n = int(input())                      
    a = list(map(int, input().split()))     
    if sum(a) % 4 == 0:
        ans = "yes"
    else:
        ans = "no"
    return ans


t = int(input())
for _ in range(t):
    print(solve())
