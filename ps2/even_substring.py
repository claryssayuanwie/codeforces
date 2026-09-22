def solve():
    n = int(input())                        # one number:         5
    s = input()         
   
    count = 0
    for i in range(n):
        if int(s[i]) % 2 == 0: #even
            count += i + 1
    print(count)

solve()

