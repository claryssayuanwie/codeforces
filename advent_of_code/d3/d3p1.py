from itertools import combinations

grid = open(0).read().splitlines()
n = len(grid)       # Number of rows
m = len(grid[0])    # Number of columns

total = 0
for r in range(n): # find all trees in cur row
    trees = []
    for c in range(m):
        if grid[r][c] == '#':
            trees.append(c) # save col idx

    # check every pair top ## pair
    for c1, c2 in combinations(trees, 2):
        dist = c2 - c1
        # check if there exists a bottom row
        if r + dist >= n:
            continue
        if grid[r+dist][c1] == '#' and grid[r+dist][c2] == '#':
            total += 1

print(total)

    


