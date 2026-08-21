def solve():
    
    n, x = map(int, input().split())        
    price_list = list(map(int, input().split()))    
   
    # logic
    price_list.sort(reverse=True) # sorted largest -> smallest (descending)
    max_bonuses = sum(price_list) // x
    big = price_list[:max_bonuses] # first #max_bonuses items
    small = price_list[max_bonuses:] 


    order = []
    s = 0 # spent so far
    si = 0 # small index
    for b in big:
        while si < len(small) and (s + small[si]) // x == s // x:
            order.append(small[si])
            s += small[si]
            si += 1
        order.append(b)
        s += b
    order += small[si:] # add remaining smalls

    print(sum(big))
    print(*order)

# test cases
t = int(input())
for _ in range(t):
    solve()

