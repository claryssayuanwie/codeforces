def solve():
    
    n = int(input())                        
    return n // 2

# time: O(t), space: O(1)

def sn(n):
        total = 0
        count = 0
        while count <=n:
            total += count
            count +=1
        return total
