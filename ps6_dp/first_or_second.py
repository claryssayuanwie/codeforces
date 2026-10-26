def solve():
    n = int(input())                        
    a = list(map(int, input().split()))    
    # replace w logic
    left = 0
    right = sum(a[1:])
    best = float('-inf')
    # let e be the idx of child never chosen by santa - leftover
    for e in range(n):
        if e > 0:
            right -= a[e] # remove a[e] from sum of right side
        best = max(best, left - right) 
        # note: elems to the left are all + when picked (either 1st or 2nd), so even if it's initial val is negative, we take abs
        # for elems to the right, it is considered 2nd so we - all the elems. however, for a[0], since no elem is to its left, a[0] can only be added, even if it is -, we do not take its abs
        if e == 0:
            left += a[e] # if e == 0, a[0] always +
        else:
            left += abs(a[e])
    return best

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())