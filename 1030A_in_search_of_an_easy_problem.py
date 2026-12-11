n = int(input())

print(
    "EASY"
    if set(input().split(" ")[:n]) == set(0)
    else "HARD"
)