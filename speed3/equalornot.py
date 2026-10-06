def solve():
    # --- input: keep what the problem needs, delete the rest ---
    s = input()                             # a string:           abcde
    
    # since it is a circle, the last elem an==a1

    if s.count('N') == 1:
        return "no"
    return 'yes'
            

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())