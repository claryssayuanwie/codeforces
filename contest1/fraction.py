def solve():
    n, m = map(int, input().split())       
    p = input()                            
    q = input() 

    # replace with logic
    top = list(p)
    bot = list(q)
    if m > n:
        print('NO')
        return
    while bot:
        letter = bot.pop() # last letter of bot popped
        if letter not in top:
            print('NO') 
            return
        top.remove(letter)

    if sorted(top) == sorted('six'):
        print('YES') 
    else:
        print('NO')
    return


t = int(input())
for _ in range(t):
    solve()
