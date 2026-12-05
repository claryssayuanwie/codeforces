def apply(n, g): # n num on screen, g generator
    # check if generator is a str that only contains digits
    if g.isdigit():
        return int(str(n) + g)
    if g[0] == '*':
        return n * int(g[1:])
    if g[0] == '/':
            return n // int(g[1:])
    # split generator A-> B
    if '->' in g:
         a, b = g.split('->')
         return int(str(n).replace(a, b))
    if g == 'oct':
         return int(oct(n)[2:])
    if g == 'bksp':
         return n // 10
    return int(str(n) + g)
    

def solve():
    generators = [g.strip('[]') for g in input().split()]
    set = {0}
    for _ in range(3):
         set |= {apply(n, g) for n in set for g in generators}
    return sum(set)
print(solve())
