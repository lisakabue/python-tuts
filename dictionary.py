# Mutable, Ordered, Key:value

# key:value
person = {}  # Init an empty object

def create_person():
    person['name'] = input("Enter your name: ")
    person['age'] = int(input("Enter your age: "))
    person['height'] = float(input("Enter your height: "))
    person['gender'] = input("Enter your gender: ")
    person['alive'] = bool(input("Is the person alive, True/ False: "))
    
    return person


print(create_person())