Dictionary_Students = {"Adam":{"Age":24},"Eve":{"Age":28},"Chris":{"Age":34}}
name = input("Enter a student's name: ")
print(name)
if name in Dictionary_Students:
    print(f"{name}'s age is {Dictionary_Students[name]}")
else:
    print(f"{name} is not found in the class.")


