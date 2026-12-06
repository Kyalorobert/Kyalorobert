#Assignment
name = "Robert Kyalo"
age = 24
city = "Nairobi"

print(f"My name is {name}, I am {age}, from {city}.")

#Exercise 2
#90+ = A, 75+= B, 60+ = C, 60 <= F

score = 78
if score >= 90:
    print("A")
elif score >= 75:
    print("B")
elif score >= 60:
    print("C")
else:
    print("F")

#LOOPS
#Even numbers
for i in range(1,21):
    if i % 2 == 0:
        print(i)

#CHALLENGE
num = int(input("Enter the number: "))
for i in range(1,11):
    print(f"{num} * {i} = {num * i}")



