def solve():
   # idea: sort boys + girls, use 2 pointers, and take abs(diff) <=1
    n = int(input())  # boys               
    a = list(map(int, input().split())) # list of boys
    a.sort() # sorted boys
    m = int(input())  # girls               
    b = list(map(int, input().split())) # list of girls
    b.sort()

    i = 0
    j = 0
    count = 0
    while i < n and j < m:
        if abs(a[i] - b[j]) <= 1:
            count += 1
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return count      
print(solve())

# .sort() -> o(n log n)
# 2 ptrs n, n -> o(n + m)
# total = o(n log n + m log m)
# space = o(1)