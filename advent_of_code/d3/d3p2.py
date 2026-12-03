from itertools import combinations

grid = open(0).read().splitlines()
n = len(grid)       # Number of rows
m = len(grid[0])    # Number of columns

total = 0
trees = set()
for r in range(n):
    for c in range(m):
        if grid[r][c] == '#':
            trees.add((c, r)) # save coord

    # choose any 2 trees and check if theres a matching 2 other trees
for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx = x2 - x1 # horizontal dist
    dy = y2 - y1 # vertical dist

    # rotate 90 deg: (dx, dy) -> (-dy, dx). flip
    p3 = (x1 - dy, y1 + dx)
    p4 = (x2 - dy, y2 + dx)
    # check if there exists a bottom row
    if p3 in trees and p4 in trees:
        total += 1

    # counterclockwise: (dx, dy) -> (dy, -dx)
    p5 = (x1 + dy, y1 - dx)
    p6 = (x2 + dy, y2 - dx)

    if p5 in trees and p6 in trees:
        total += 1

print(total // 4)

    


