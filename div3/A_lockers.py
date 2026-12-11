def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n = int(input())                        # one number:         5
    lockers = list(map(int, input().split()))     # i is idx, key
    white = [locker for locker in lockers if locker % 3 != 2]
    # return smallest white locker num
    return min(white) if white else -1


t = int(input())
for _ in range(t):
    print(solve())
