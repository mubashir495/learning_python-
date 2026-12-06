# mylist =['apple', 'banana', 'cherry', 'date', 'elderberry']


# # Accessing elements in the list    

# print(mylist[1:3]) 
# print(mylist[0:4])
# mylist[2] = 'coconut'  # Modifying an element in the list 
# print(f"Modified list: {mylist}")
# mylist.append('fig')  # Adding an element to the end of the list
# print(f"List with added element: {mylist}")

# mylist.remove('banana')  # Removing an element from the list
# print(f"List after removal: {mylist}")

# mylist.sort()  # Sorting the list in ascending order
# print(f"Sorted list: {mylist}")

# mylist.reverse()  # Reversing the order of the list
# print(f"Reversed list: {mylist}")

# mylist.insert(2, 'grape')  # Inserting an element at a specific index
# print(f"List with inserted element: {mylist}")

# mylist.pop()  # Removing the last element from the list
# print(f"List after popping last element: {mylist}")






# list1 = [1, 2, 3, 4, 5]

# n=[]
# for i in  list1[5:1:-1] :
#         n.append(i*i)
# print(f"New list with squares: {n}")


# squares_comp=[i*i for i in list1 if i<4]

# print(f"New list with squares using list comprehension: {squares_comp}")







mark =[];

students = int(input("Enter the number of students: "))
mark.append(students)

students1 = int(input("Enter the number of students: "))
mark.append(students1)
students2 = int(input("Enter the number of students: "))
mark.append(students2)
students_3 = int(input("Enter the number of students: "))
mark.append(students_3)
students_4 = int(input("Enter the number of students: "))
mark.append(students_4)
students_5 = int(input("Enter the number of students: "))
mark.append(students_5)
students_6 = int(input("Enter the number of students: "))
mark.append(students_6)


print(f"List of marks: {mark}")




dict = {
    "name": "ayesh",
    "age": 22,
    "city": "lahore",
    "marks": [90, 85, 92]

}

# print(f"name: {dict['name']}")
# print(f"age: {dict['age']}")
# print(f"city: {dict.get('citys')}")
# print(f"marks: {dict['marks']}")

# print(f"Dictionary keys: {dict.keys()}")
# print(f"Dictionary values: {dict.values()}")
print(f"Dictionary items: {dict.items()}")

dict.update({"name": "mubashir", "age": 23, "city": "karachi"})
print(f"Dictionary items: {dict.items()}")


# set 
# now i want to show you how to use set in python


a = {1, 2, 3, 4, 5,3,5,4,5,6,564,6,7,4,8,}

print(f"Set a: {a}")

print(f"Length of set a: {len(a)}")
print(f"Type of set a: {type(a)}")

a.add(10)  # Adding an element to the set
print(f"Set a after adding 10: {a}")

print(f"Is 3 in set a? {'Yes' if 3 in a else 'No'}")

a=set()
total_students = int(input("Enter the number of students: "))
for i in range(total_students):
    setvalue = input(f"Enter value for student {i+1}: ")
    a.add(setvalue)
print(f"Set a: {a}")


a= set();
total_students = int(input("Enter the number of students: "))

for i in range(total_students):
    setvalue = input(f"Enter value for student {i+1}: ")
    a.add(setvalue)
print(f"Set a: {a}")


a={}

total_students = int(input("Enter the number of students: "))
dictvalus = {}
for i in range(total_students):
    student_name = input(f"Enter name for student {i+1}: ")
    student_mark = int(input(f"Enter mark for student {i+1}: "))
    dictvalus[student_name] = student_mark

print(f"Dictionary of students and marks: {dictvalus}")



# . Set Operations (Union, Intersection, Difference, Symmetric Difference)

a={1, 2, 3, 4, 5}
b={4, 5, 6, 7, 8}

print(f"Set a: {a}")
print(f"Set b: {b}")

print(f"Union of a and b: {a.union(b)}")

print(f"Intersection of a and b: {a.intersection(b)}")

print(f"Difference of a and b (a - b): {a.difference(b)}")

print(f"Symmetric Difference of a and b: {a.symmetric_difference(b)}")

print(f"Is a subset of b? {'Yes' if a.issubset(b) else 'No'}")
print(f"Is a superset of b? {'Yes' if a.issuperset(b) else 'No'}")




get_user_input = int(input("Enter a string: "))

# if get_user_input%2 == 0:
#     print(f"The number {get_user_input} is even.")
# else:
#     print(f"The number {get_user_input} is odd.")

# make persentage calculator
marks = []

total_students = int(input("Enter the number of students: "))

for i in range(total_students):
    score = int(input(f"Enter marks for student {i + 1}: "))
    marks.append(score)

average = sum(marks) / total_students if total_students > 0 else 0

print(f"Marks list: {marks}")
print(f"Average marks: {average}")