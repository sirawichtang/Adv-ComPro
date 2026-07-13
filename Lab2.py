print("Assignment 1")
number = 7
print(f"Number : {number}")
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
print()

print("Assignment 2")
score = [100,89,75,64,53,42]
print(f"score : {score}")
for n in score:
    if 90 <= n <= 100:
        print("A")
    elif 80 <= n <= 89:
        print("B")
    elif 70 <= n <= 79:
        print("C")
    elif 60 <= n <= 69:
        print("D")
    else:
        print("F")
print()

print("Assignment 3")
age = 18
status = "Adult" if age >= 18 else "Minor"
print(status)
print()

print("Assignment 4")
numbers = [1,2,3,4,5]
modified_numbers = [n + 10 if n % 2 == 0 else n - 1 for n in numbers]
print(modified_numbers)
print()

print("Assignment 5")
fruits = ["apple", "banana", "cherry"]
for i in fruits:
    print(i)
print()

print("Assignment 6")
num = range(0,11)
for i in num:
    print(i**2)
print()

print("Assignment 7")
i = 0
while i < 5:
    i+=1
    print(i)
print()

print("Assignment 8")
for i in range(1,11):
    print(i)
    if i == 5:
        break
print()

print("Assignment 9")
for i in range(1,11):
    if i == 5:
        continue
    print(i)
print()

print("Assignment 10")
inventory = {
    "pencil" : 10,
    "pen" : 5,
    "eraser" : 3,
    "paper" : 7
}
for i in inventory:
    print(f"{i} : {inventory[i]}")
print()