from collections import Counter, defaultdict

def dc(p):
    # base case
    if len(p) == 1:
        return 0
    # divide
    mid = len(p) // 2
    left = p[:mid]
    right = p[mid:]
    # conquer
    a = dc(left)
    b = dc(right)
    if a == -1 or b == -1:
        return -1
    if max(left) < min(right):
        return a + b
    elif max(right) < min(left):
        return a + b + 1 
    else:
        return -1

def solve():
   
    m = int(input())                     
    p = list(map(int, input().split()))     
    ans = dc(p)
    return ans

t = int(input())
for _ in range(t):
    print(solve())

