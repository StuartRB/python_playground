from learning.constants import VERSION
from learning.functions import print_date_time, greet, add

item = 'Banana'
Item = "Apple"
item_name = 'Orange'

print(item, Item)
print(item_name + " hello")

integer = 1
integer_as_string = "2"
word = 'text'
isHappy = True
naughty_list = ['Joe', 'Dan', 'Sam']
print(integer)
print(word)
print(isHappy)
print(naughty_list)
print(type(naughty_list))
print(str(integer))
print(integer + int(integer_as_string))
print(str(integer) + integer_as_string)

age = 28
isHappy = False

if age > 21:
    print("you are old")
elif age > 18:
    print("you are younger")
else:
    print("you are not old")

if isHappy:
    print("happy")
else:
    print("not happy")

for i in range(5):
    print("hello", i + 1)
    print(range(5))

name_list = ['Joe', 'Dan', 'Sam']
for name in name_list:
    print(name)

while True:
    user_input = input("Enter a number: ")
    if user_input.casefold() == "quit".casefold() or user_input.casefold() == "q":
        print("quitting...")
        break
    else:
        print('You picked: ', user_input)


def say_name(name):
    print("Hello", name)


say_name("Joe")
say_name("Dan")
say_name("Sam")


def do_nothing():
    pass


num = input("Enter a number: ")
try:
    print('answer=', 10 + int(num))
except:
    print("can't do that")

a_tuple = (29, 'Stu')
print(a_tuple)
age, name = a_tuple
print(age, name)

def get_people():
    return [
        ('Joe',15,"human"),
        ('Dan',12, "human"),
        ('Sam', 10, "monkey")
    ]

for name, age, species in get_people():
    print(name, species)

# type annotations
name: str = 'Stu'

# constant convention
print(VERSION)

print_date_time()

greet("Stu")

print(add(1.0, 4.5))

class Car:
    def __init__(self, make: str, model: str, year: int) :
        self.make = make
        self.model = model
        self.year = year

    def drive(self, driver: str):
        print(driver, "is driving the", self.make, self.model)

    def get_info(self):
        print(self.make, self.model, self.year)

    def __str__(self):
        return f"{self.make} {self.model} {self.year}"

truck: Car = Car('Mercedes', 'GLB', '2023')
print(truck.make)
print(truck.model)
print(truck.year)

truck.drive('Stu')
truck.get_info()

# dunder methods (double underscore)
# think of overriding toString() on a java class

print(truck)