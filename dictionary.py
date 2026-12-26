courses = {"Math": "Mathematics", "Sci": "Science", "Eng": "English", "Hist": "History", "Art": "Art"}
print(courses['Sci'])  # Output: Mathematics
print(courses.get("Math"))  # Output: Mathematics

# courses.pop("Math")
# courses.popitem()
# courses.popitem()
print(courses)

for x in  courses:
    print(x, courses[x])
print()
for key in courses.keys():
    print(key)

 #len
n = len(courses)
print("Length of dictionary ,", n)

#Str 
print("String ,", str(courses))

#Type
print("Type of ," , type(courses))


#Sets
setexample = {1,2,3,4,5,10,10}
print(setexample)
print(1 in setexample)

