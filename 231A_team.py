n = int(input())

print(
    sum(
        [1 if input().count("1") > 1 else 0 for _ in range(n)]
    )
)