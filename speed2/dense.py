def solve():
    n = int(input())  
    a = list(map(int, input().split()))  

    # replace with logic
    count = 0

    for i in range(n - 1):
        big = max(a[i], a[i + 1])
        small = min(a[i], a[i + 1])
        while big / small > 2:
            small *= 2
            count += 1
    return count
                
            
    # ans = 0
    # return ans

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())