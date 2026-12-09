k, n ,w = map(int, input().split()[:3])

cost = (k * (w) * (w+1))//2
print(
    cost - n 
    if cost > n
    else 0
)