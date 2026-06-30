t = int(input())
for _ in range(t):
  n, k = map(int, input().split())
  ans = 0
  # initial cost
  cost = 1
  while n >= cost:
    take = min(k, n // cost)
    ans += take
    # update budget
    n -= take * cost
    cost *= 2
  print(ans)