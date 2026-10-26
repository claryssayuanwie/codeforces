def solve(  ):
    n = int(input())                        
    a = list(map(int, input().split()))    
    # replace w logic
    x = 0
    if all(val > 0 for val in a):
        x = sum(a[:-1])
    memo = {}

    def f(first, next):
        if next == n: # only 1 child left, can't do more operations
            return 0
        # check if ans is avail from an earlier call
        if (first, next) in memo:
            return memo[(first, next)]
        # else, calculate and save
        memo[(first, next)] = max(a[first] + f(next, next + 1), 
                                  -a[next] + f(first, next + 1))
        # return ans in f
        return memo[(first, next)]
    # call f with idx 0, 1 as starting indices
    x = f(0,1)
    return x

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())