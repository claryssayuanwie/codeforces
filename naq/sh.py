def solve():
    n = int(input())         
    s = "sh"           
    return s.join(["h"]*n)

t = int(input())
for _ in range(t):
    print(solve())  

# single test case: delete the t loop and just use print(solve())