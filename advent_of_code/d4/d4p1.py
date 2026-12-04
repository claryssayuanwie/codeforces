

def solve(s):                 
    for k in range(1, len(s) + 1):
        pattern = ['?'] * k # test max len k, and set # idk color
        for ori, c in enumerate(s):
            if c == '?':
                continue
            pos = ori % k # test repeating pattern pos
            # check conflicts: does pos alr hv an assigned color? is assigned color diff from curr color?
            if pattern[pos] != '?' and pattern[pos] != c:
                break
            pattern[pos] = c # store c at index pos
        else:
            return k


total = 0
for s in open(0).read().splitlines():
    total += solve(s)

print(total)