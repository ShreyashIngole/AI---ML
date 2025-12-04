student = {
    "name": "Shreyash",
    "age": 24,
    "city": "Yavatmal"
}

print(student["name"])
print(student["age"])

student["grade :"] = "A"

student["city :"] = "Mumbai"

for key, value in student.items():
    print(key, value)



#functions

def greet():
    print("Hello!")

greet()


def add(a, b):
    return a + b

print(add(5, 3))  # 8

def person_info(name, age):
    print(f"My name is {name} and I am {age} years old.")


#commit
