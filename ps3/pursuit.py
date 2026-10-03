def solve():

    n = int(input())                        # stages done
    a = list(map(int, input().split()))     # list of my points per stage
    a.sort(reverse=True)
    b = list(map(int, input().split()))     # ilya list
    b.sort(reverse=True)

    def works(x):
        keep = (n + x) - ((n + x) // 4)
        my_old = max(0, keep - x) # real scores we get to keep
        my_score = 100 * x + sum(a[:my_old])
        ilya_score = sum(b[:keep])
        return my_score >= ilya_score
    low, high = 0, n
    while low < high:
        mid = (low + high) // 2
        if works(mid): # go lower for min
            high = mid
        else:
            low = mid + 1
    return low
        

    

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())_