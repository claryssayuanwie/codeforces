def solve():
    # --- input: keep what the problem needs, delete the rest ---
   
    n, k = map(int, input().split())        # few named numbers:  5 3
    a = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5

    
    # replace with logic
    # check if weather is good
    # use count
    i = 0
    count = 0

    while i + k <= n:
        j = i
        while j < i + k and a[j] == 0:
            j += 1
        while j == i + k: 
            # confirm hike count
            count += 1
            # skip a day
            i += k + 1

        else:
            i = j + 1
    return count
        
t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())