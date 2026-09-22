def solve():
    n = int(input())                        # one number:         5
    v = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5
    m = int(input())   
    s = sorted(v)

    prefix_s = [0]
    for num in s:
            prefix_s.append(prefix_s[-1] + num)
    prefix_v = [0]
    for num in v:
            prefix_v.append(prefix_v[-1] + num)
    
    for i in range(m):
        type, l, r = map(int, input().split()) 
        if type == 1:
            print(prefix_v[r] - prefix_v[l -1])

        else:
            print(prefix_s[r] - prefix_s[l -1])

solve()

