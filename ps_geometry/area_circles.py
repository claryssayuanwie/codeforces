import math
def solve(): 
    x1, y1, r1 = map(int, input().split())       
    x2, y2, r2 = map(int, input().split())       
    PI = math.pi
    dx = x2 - x1
    dy = y2 - y1
    d = math.sqrt(dx**2 + dy**2)
    # if cicles hv no overlap
    if d >= r1 + r2:
        area = 0
        return area
        # smaller cicle in big cir
    if d <= abs(r1 - r2):
        r = min(r1, r2)
        area = PI * r**2
        return area
    alpha = 2 * math.acos( (r1**2 + d**2 - r2**2)/ (2 * r1 * d))
    beta = 2 * math.acos((r2**2 + d**2 - r1**2) / (2 * r2 * d))
    area = 0.5 * r1* r1 * (alpha - math.sin(alpha)) + 0.5 * r2 * r2 * (beta - math.sin(beta))
    return area
print(solve())

