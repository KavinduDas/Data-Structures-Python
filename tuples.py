values = (1,2,3,4,5,6,7,8,9,10)

print(values[1:5])
print(values[1:8:2])
print(values[0:10:3])
print(values[1:])
print(values[:5])
print(values[:10:3])

temp = ("Sri lanka" , "India", "Pakistan", "Bangladesh", "Nepal", 10)
print(temp)
temp = list(temp)

temp.append("Bhutan")
temp.pop(1)
print(temp)