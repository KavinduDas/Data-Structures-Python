#create a list of squares for even numbers 
x =0
for x in range(10):
    x = x+1 
    if x % 2 == 0:
        print(x*x)

l = [x*x for x in range(10) if x % 2 == 0]
print(l)

list1= [1,5,0 ,20,6,99,10,15]

max_l = min_l = list1[0]

for item in list1:
    if item > max_l:
        max_l = item
    if item < min_l:
        min_l = item
print("max : ", max_l)
print("min : ", min_l) 
