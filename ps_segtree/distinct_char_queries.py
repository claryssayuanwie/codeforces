def solve():
    # --- input: keep what the problem needs, delete the rest ---
    s = list(input())                           
    q = int(input())                        # one number:         5

    for _ in range(q):
        query = input().split()
        if query[0] == '1':
            # update 1 pos c
            pos = int(query[1]) - 1
            s[pos] = query[2]
        else:
            # 2 l r - count # unique elems in lr incl lr
            l = int(query[1]) - 1
            r = int(query[2]) # bc it counts up to int(query[2]) - 1
            substr = s[l:r]
            unique = set(substr)
            ans = len(unique)
            print(ans)

solve()

# single test case: delete the t loop and just use print(solve())