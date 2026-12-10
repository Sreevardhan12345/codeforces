n, h = map(int,input().split()[:2])
a = list(map(int,input().split()[:n]))

print(
    sum(
        [
            1
            if i <= h
            else 2
            for i in a
        ]
    )
)