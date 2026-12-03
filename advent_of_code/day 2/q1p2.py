from collections import Counter
# track / waypoints remain constant - repetition of roygbv
# if input @ r: if at r: move another 6, else: x steps til next red pt
s = input()
cur = 0
total = 0 
freq = Counter(s)
colors = {'r': 0, 
          'o': 1, 
          'y': 2, 
          'g': 3, 
          'b': 4, 
          'v': 5}
order = 'rvbgyo'

for c in order:
    if freq[c] == 0:
        continue
    target = colors[c]
    dist = (target - cur) % 6
    if dist == 0:
        dist = 6
    # for every c-c pair, *6; freq[c] - 1
    dist += (freq[c] - 1) * 6
    cur += dist
    total += dist
print(total)
