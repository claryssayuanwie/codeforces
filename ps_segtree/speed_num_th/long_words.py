
def solve():
    # --- input: keep what the problem needs, delete the rest ---
    s = input()  
    chars = list(s)                          

    # replace with logic
    c = len(chars)
    if c > 10:
        s = chars[0] + str(c - 2) + chars[c - 1]
        print(s)
    else:
        print(s)


n = int(input())
for _ in range(n):
    solve()

# single test case: delete the t loop and just use print(solve())