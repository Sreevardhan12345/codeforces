#bruteforce for now
year = int(input())
result = year+1
def is_magic(year):
    year = (str(year))

    return sorted(''.join(year)) == sorted(''.join(set(year)))
while(not is_magic(result)):
    result += 1
    
print(result)