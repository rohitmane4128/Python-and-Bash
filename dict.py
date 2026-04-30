dict = {"rohan":85,"pratham":95,"priyanshu":80,"satyarth":90}

print(dict)

# adding a new key-value pair to the dictionary
dict["pranav"] = 75
print(dict)

# updating the value of an existing key

dict["pratham"] = 60
print(dict)

# print all student grades
for student, grade in dict.items():
    print(student, grade)
