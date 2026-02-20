
# structured data types

my_personal_data = {"name": "Fabricio", "profession": "scientist"} #dictionary
my_books = ["math for computer science", "data structures and algorithms"] #list 

print("My name is: ", my_personal_data["name"])
print("My second book is: ", my_books[1])

print(my_personal_data.keys()) 
print(my_personal_data["name"]) 

# Basic if-elif-else control

x = int(input("Type a number (x: integer): "))
y = int(input("Type another number (y: integer): "))
if x < 1:
    print('x is less than 1')
else:
    print('x is greater than or equal to 1')

if y > 3:
    print('y is greater than 3.')
elif y==3:
    print('y is equal to 3.')
else:
    print('y is less than 3. ')
    
# Basic match-case example

personal_data = {"name": "Fabricio", "age": 46 , 
                 "profession": "scientist"}

match personal_data:
    case {"name": "Fabricio", "age": 46 }:
        print("Found 2 values!")

    case {"name": name, "age": age }:
        print("Found 2 keys! Name: %s , Age: %s" %(name,age))
        
    case {"name": "Fabrício", "age": 46 }:
        print("Found!")

    case _ :
        print("Not found!")

# Simple iteration using for

best_subjects = ["data structures", 
                 "math for computer science"]

for idx, subject in enumerate(best_subjects):
    print(idx, subject)

for i in range(len(best_subjects)):
    print(best_subjects[i])

# Sometimes, functions do not return any value

def print_name(name):
    print(name)

print(type(print_name("Fabricio")))

# Calling packages and modules

import mathematics                                       # access to all modules inside the package
from mathematics import transcendentals                  # access to all modules inside the package 
from mathematics.algebraic import sum as addition       # access to all modules inside the package

print("2 * 6 = ", mathematics.algebraic.product(2,6))
print("2^4 = ", transcendentals.power_of_two(4))
print("PI approximation: ", transcendentals.PI)
print("9 + 11 = ", addition(9,11))
