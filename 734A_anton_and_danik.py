half= int(input())/2
scores = input()
print(
    "Anton"
    if scores.count("A") > half
    else "Danik" 
    if scores.count("A") < half
    else "Friendship"
)