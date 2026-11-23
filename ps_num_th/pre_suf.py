def zFunction(s):
    n = len(s)
    z = [0] * n
    l, r = 0, 0

    for i in range(1, n): # check each pos
        if i <= r: # reuse prev matches
            k = i - l

            # Case 2: reuse the previously computed value
            z[i] = min(r - i + 1, z[k])

        # Try to extend the Z-box beyond r
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1

        # Update the [l, r] window if extended
        if i + z[i] - 1 > r:
            l = i
            r = i + z[i] - 1

    return z

s = input()
n = len(s)
z = zFunction(s)

z[0] = n # full str
count = [0] * (n+1)

# count exact match lengths
for x in z:
    count[x] += 1
    # if a len(pre) == 3, then some len(pre) shld also count

for i in range(n - 1, 0, -1): # for every pre len, incl all longer pre matches. work backwards, stop at 1, empty pre not incl
    count[i] += count[i + 1] # if pre of len 3 exists, then pre of 2 also exists

ans = []

for i in range(n - 1, -1, -1): # for every suf, check if pre matches, stop at 0, regular counting
    if i + z[i] == n:
        ans.append((z[i], count[z[i]]))

print(len(ans))

for l, c in ans:
    print(l, c)