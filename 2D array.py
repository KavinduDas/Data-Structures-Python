from array import *

T = [[0,1,2,3], [4,5,6,7],[8,0,10,11],[12,13,14,15]]

print(T[1][2])

T.insert(1,[0,0,0,0])
print(T)

for r in T:
    for c in r:
        print(c, end=" ,")
    print()

del T[3]
for r in T:
    for c in r:
        print(c , end =" ")
    print()

T[0] = [12,12,12]
T[1][1] = 5
for r in T:
    for c in r:
        print(c , end =" ")
    print()


