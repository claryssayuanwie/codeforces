def solve():
    
    n = int(input())                       
    a = list(map(int, input().split()))     
                           
    # replace with logic
    seen = {}
    b = [0] * (n + 1)
    owner = [0] * (n + 1) # owner[target]
    count = 0

    for giver, target in enumerate(a, start=1):
        if owner[target] == 0: # target is free
            b[giver] = target
            owner[target] = giver
            count += 1

    free_givers = [i for i in range(1, n + 1) if b[i] == 0]
    free_targets = [i for i in range(1, n + 1) if owner[i] == 0]

    for giver, target in zip()

    count = len(seen)
    return count

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())