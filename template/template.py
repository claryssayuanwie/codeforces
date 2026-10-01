def solve():
    n = int(input()) # shops selling drink
    x = list(map(int, input().split())) # list of prices
    x.sort()
    q = int(input()) # days V wants to buy drink
    for i in range(q):
        m = int(input())
        # use binary search to find m as target
        low = 0
        high = n - 1 # 0 indexed
        while low <= high:
            mid = (low + high) // 2
            if x[mid] <= m:
                low = mid + 1 # low is the start of unaffordable places!
            else:
                high = mid - 1
        print(low)

solve()