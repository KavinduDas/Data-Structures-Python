L = [10 , 15, 25 , 30]

n = len(L)

for i in range(n):
    print(L[i] , end = "\t")
print()


q = int(input('Enter your number :'))
found = False

for r in L:
    if r == q:
        found = True
        break
    
if(found == True):
    print("Number found")
else:
    print("Number Not Found")

total = 0

for item in L:
    total = total + item

print(total)


list1 = [1,2,3,4,5,6,7,8]
list2 = [4,3,2,1]

list3 = list1 + list2
print(list3)
k = len(list1)

print(list1[k-2])

b = list1[::3]
print(b)