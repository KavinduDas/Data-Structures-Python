list_1 = []

for i in range(3):
    i = int(input('Enter a number :'))
    list_1.append(i)
print(list_1)

# list_1.clear()
print(list_1)

x = 10
y = list_1.count(x)
print("no of occurences : ", y)


print(list_1.index(x))

index = 1
value = 50

list_1.insert(index,value)
# print(list_1)


list_1.sort(reverse=True)
print(list_1)