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
best = 0 # store largest z val
ans = 0
for i in range(1, n):
    # check if matching substr reaches end of str (n)
    # best >= z[i] checks if substr found in the mid too
    if i + z[i] == n and best >= z[i]: 
        ans = max(ans, z[i])
    best = max(best, z[i])
if ans > 0:
    print(s[:ans]) # print the first ans chars
else:
    print('Just a legend')
