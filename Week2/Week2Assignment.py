#Exercise 1

fruits = ["mango", "apple", "berry", "orange", "banana"]
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)

fruits.append("pineapple")
print(fruits)

#Exercise 2
student = {"name": "Robert Kyalo", "age": "24", "grade": "B"}
for key, value in student.items():
    print(f"{key}: {value}")

#Exercise 3
students = [{"name": "Robert Kyalo", "age": "24", "grade": "B"}, 
           {"name": "Eric Otieno", "age": "26", "grade": "A"},
           {"name": "Duncan kitonyi", "age": "27", "grade": "B"},
           {"name": "Margaret Nthenya", "age": "23", "grade": "c"},
           {"name": "Sarah Mumbua", "age": "22", "grade": "A"}
]

for student in students:
    print(f"{student["name"]}: {student["grade"]}")

#Exercise 4

phonebook = {"Abdul": "0752346383", "Edward": "0701321632", "Lavin": "0712936421"}

for name, number in phonebook.items():
    print(f"{name}: {number}")


phonebook = {"Abdul": "0752346383", "Edward": "0701321632", "Lavin": "0712936421"}

for i, number in phonebook.items():
    print(f"{i}: {number}")