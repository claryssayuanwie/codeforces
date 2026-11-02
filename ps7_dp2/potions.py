import heapq # we want to use a min heap
def solve():
    n = int(input())                       
    a = list(map(int, input().split()))    
    # logic
    pq = []
    health = 0

    for i in a:
        health += i
        heapq.heappush(pq, i) # drink potion
        if health < 0:
            health -= heapq.heappop(pq) # undrink the most negative potion drank so far

    
    ans = len(pq)
    return ans

print(solve())