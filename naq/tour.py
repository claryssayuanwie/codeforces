def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n, k = map(int, input().split())                     
    v = list(map(int, input().split())) 
    for _ in range(n):
        a, b = map(int, input().split()) 
    paths = [(a,b)]
    


    target =  k
    profit = 0
    for i, j in v:
        if v[i] < v[j]:
            profit -= v[j] - v[i]
        else:
            profit += v[i] - v[j]
        


    # replace with logic
    ans = 0
    return ans


      
print(solve())

# single test case: delete the t loop and just use print(solve())