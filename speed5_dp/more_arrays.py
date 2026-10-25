def solve():
    
    n = int(input())                        
    a = list(map(int, input().split()))   

    if n == 0:
        return 0
    
    count = 1
    last = a[-1]
    dp = [0] * (n + 1)
    max = 0
    prev = 0
    ans = 0
    


t = int(input())
for _ in range(t):
    print(solve())

# did not solve
