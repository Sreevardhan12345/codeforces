for k in range(5):
    input_values = list(map(int, input().split()[:5]))
    if 1 in input_values:
        print(abs(k-2)+abs(input_values.index(1)-2))
        break