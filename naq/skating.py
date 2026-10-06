def solve():

    t = int(input())
    for _ in range(t):
        n, m = map(int, input().split()) # n= num elem , m : constraints
        for constraint in range(m):
            a, b = map(int, input().split())   
            pair = (a, b)
            pairs = [pair]
            pairs.sort()
            a = [a]
            b = [b]
            i = 0
            j = 0
            count = 0
            while i < n:
                for p in pairs:
                    if abs(a[i] - a[i + 1]) != 1 or abs(b[i] - b[i + 1]) != 1:
                        count += 1
            return count



    

    





    print(solve())
