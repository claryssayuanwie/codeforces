def solve():

    n, k = map(int, input().split())        
    a = list(map(int, input().split()))     
    
    cost = 0
    med_idx = n // 2
    low = a[med_idx] # med val
    high = low + k

    while low < high:
        target = (low + high) // 2
        for i in range(med_idx, n):
            if a[i] <= target: 
                cost += target - a[i]
            if cost > k:
                high = target - 1
            else:
                low = target + 1
    return low

print(solve())

# single test case: delete the t loop and just use print(solve())