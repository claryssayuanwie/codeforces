# track / waypoints remain constant - repetition of roygbv
# if input @ r: if at r: move another 6, else: x steps til next red pt
s = input()
colors = {'r': 0, 
          'o': 1, 
          'y': 2, 
          'g': 3, 
          'b': 4, 
          'v': 5}

cur = 0 # we start track at red
total = 0
for c in s:
    target = colors[c]
    dist = (target - cur) % 6 # ex, if we start at red, and input=b, we wanna move 4 steps
    if dist == 0:
        dist = 6
    cur += dist
    total += dist
print(total)
