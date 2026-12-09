n, k = (int(param) for param in input().split(" ")[:2])

value_list = [int(param) for param in input().split()[:n]]

qualifying_score = value_list[k-1] if value_list[k-1] > 0 else 1   
    
print(
    len(
        [val for val in value_list if val >= qualifying_score]
    )
)