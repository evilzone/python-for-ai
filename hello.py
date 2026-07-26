# This works:
"""this is multi-line quotethis is"""

name = "Alice"
age = 25

name = "Dave"

temperature = 25

if temperature > 25:
    print("It's hot!")
else:
    print("It's nice weather!")


for i in range(0, 5):
    print(i)

age = 25
has_licence = False

my_list = ["Alice", 25, age, True, has_licence]

name = my_list[0]
age = my_list[1]

person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

person
person["age"]
person["name"]
person["licence"] = True
del person["licence"]

person.keys()
person.values()
person.items()

# Empty tuple
empty = ()

# Tuple with items
point = (3, 5)
colors = ("red", "green", "blue")

colors[0] = "blue"

empty_set = set()

numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange"])
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)


def greet(): 
    print("hello!")
    print("hello again!")
    pass

greet()


def check_weather():
    temperature = 16
    if temperature > 25:
        print("It's hot!")
    else:
        print("It's nice weather!")

check_weather()


def greet(name):
    print(f"Hello, {name}")

greet(name = "Alice")


def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"total price: ${final_price}")

calculate_total(price=100, tax_rate=0.08, discount=10)


def add_print(a, b):
    print(a + b)

add_print(a=5, b=10)


def add_return(a, b):
    return a + b

add = add_return(2, 3)

import datetime

today = datetime.date.today()
print(today)

import os

current_dir = os.getcwd()
print(current_dir)

import json

data = {"name": "Abhinav", "age": 37}

json_string = json.dumps(data)

import pandas as pd


import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)


import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")


class Dog:

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        pass

class Cat:

    def __init__(self, name, color):
        self.name = name
        self.color = color
        pass

jerry = Dog(name="Jerry", breed="Labrador")
jerry.name
jerry.breed


class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)        # gpt-3.5-turbo
print(prod_config.model)       # gpt-4
print(prod_config.max_tokens)  # 1000


class DataValidator:
    def __init__(self):
        self.errors = []
    
    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors

# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']



# Parent class - general animal
class Animal:
    def __init__(self, name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"

# Child class - specific animal
class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

# Create a dog - using positional argument
my_dog = Dog("Buddy")
# Or with named argument
my_dog2 = Dog(name="Max")

# Dog can do animal things (inherited)
print(my_dog.eat())    # Buddy is eating
print(my_dog.sleep())  # Buddy is sleeping

# Dog can also do dog things
print(my_dog.bark())   # Buddy says woof!