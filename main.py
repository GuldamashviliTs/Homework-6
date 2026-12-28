#Task 1
numbers = [10, 25, 30, 15, 20]

total = 0
count = 0

for num in numbers:
    total += num
    count += 1

average = total / count

print("List:", numbers)
print("Sum:", total)
print("Average:", average)


#Task 2
items = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print("Original list:", items)
print("Unique elements:", unique_items)


#Task 3
import random

numbers = [random.randint(-50, 50) for _ in range(20)]
even_numbers = [num for num in numbers if num % 2 == 0]

print("All numbers:", numbers)
print("Even numbers:", even_numbers)


#Task 4
persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]

while True:
    first_name = input("Enter first name (or 'stop' to quit): ").strip()
    if first_name.lower() == "stop":
        break

    matches = [p for p in persons if p[0].lower() == first_name.lower()]

    if not matches:
        print("First name not found in the list.")
        continue

    last_name = input("Enter last name (or 'stop' to quit): ").strip()
    if last_name.lower() == "stop":
        break

    found = False
    for person in matches:
        if person[1].lower() == last_name.lower():
            print(f"{person[0]} {person[1]} is {person[2]} years old.")
            found = True
            break

    if not found:
        print("Last name not found for this first name.")