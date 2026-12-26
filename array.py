from array import * 
array_1 = array('i' , [10,20,30,40])

for x in array_1:
    print(x)

print(array_1[1])
print(array_1.index(40))

# unpack array
print(array_1)
print(*array_1)



for i,x in enumerate(array_1):
    print(i , x)

array_1.insert(1,50)
for i in range(len(array_1)):
    print(i, array_1[i])

array_1.remove(50)
for i in range(len(array_1)):
    print(i,array_1[i])