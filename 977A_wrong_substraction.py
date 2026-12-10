n ,k = map(int,input().split()[:2])
for _ in range(k):
    if n%10 == 0:
        n = n//10
    else:
        n -=1
        
print(n)