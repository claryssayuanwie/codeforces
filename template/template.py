def solve():
    n = int(input()) # shops selling drink
    x = list(map(int, input().split())) # list of prices
    q = int(input()) # days V wants to buy drink
    for i in range(q):
        m = int(input())
        count = 0
        for price in x:
            if m >= price:
                count += 1
            else:
                count += 0
        print(count) 
        
solve()