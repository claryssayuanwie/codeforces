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
    seen = {0} # all unique numbers generated so far
    current = {0} # nums to apply generators to

    while current:
        new = set()
        for n in current:
             for g in generators:
                x = apply(n, g)
                if x <= 9999 and x not in seen:
                    new.add(x) # explore x in the next round
                    seen.add(x) # record x as a generated elem
        current = new
    return sum(seen)

print(solve())
    

