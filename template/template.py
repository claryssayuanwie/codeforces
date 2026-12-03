from collections import Counter, defaultdict

def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n = int(input())                        # one number:         5
    n, k = map(int, input().split())        # few named numbers:  5 3
    a = list(map(int, input().split()))     # list of numbers:    1 2 3 4 5
    a = [int(input()) for _ in range(t)]       # Known number of lines
    a = list(map(int, open(0).read().split()))  # Unknown number of lines
    s = input()                             # a string:           abcde
    grid = open(0).read().splitlines()
    n = len(grid)       # Number of rows
    m = len(grid[0])    # Number of columns

    # replace with logic
    ans = 0
    return ans

t = int(input())
for _ in range(t):
    print(solve())

# single test case: delete the t loop and just use print(solve())