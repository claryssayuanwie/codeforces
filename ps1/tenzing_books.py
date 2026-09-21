def solve():
    n, x = map(int, input().split())    # n: num of elems in each stack, x: fav num
    s1 = list(map(int, input().split()))    
    s2 = list(map(int, input().split()))    
    s3 = list(map(int, input().split())) 
    u = 0   

    for stack in [s1, s2, s3]:
        for book in stack:
            if (book | x) != x:
                break
            u |= book
        return "Yes" if u == x else "No"

t = int(input())
for _ in range(t):
    print(solve())
