a, b = map(int, input().split()[:2])
i = 0
while a <= b:
    a *= 3
    b *= 2
    i += 1
else:
    print(i)