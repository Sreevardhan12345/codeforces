n_stops = int(input())

min_cap, curr = 0,0
passenger_list = [map(int,input().split()[:2]) for _ in range(n_stops)]

for stop in passenger_list:
    _out, _in = stop
    curr = curr - _out + _in
    min_cap = max(curr, min_cap)
    
print(min_cap)