student={
    "name": "Subarta Das",
    "age": 20,
    "course": "B.Tech",
    "city": "Barasat"
}

def print_student(s):
    print("Name:", s["name"])
    print("Age:", s["age"])
    print("Course:", s["course"])
    print("City:", s["city"])

def add_key_value(s):
    key=input("Enter the key to add:")
    value=input("Enter the value:")
    s[key]=value

def update_value(s):
    key=input("Enter the key to update:")
    if key in s:
        value=input("Enter the new value:")
        s[key]=value
    else:
        print("Key not found!")

def remove_key(s):  
    key=input("Enter the key to remove:")
    if key in s:
        del s[key]
    else:
        print("Key not found!")

def display_key_value(s):
    key=input("Enter the key to display its value:")
    if key in s:
        print("Value:", s[key])
    else:
        print("Key not found!")

def dictionary_methods(s):
    print("Keys:", s.keys())
    print("Values:", s.values())
    print("Items:", s.items())


while True:
    print("===Dictionary Operations===")
    print("1. Print Student Details\n2. Add Key-Value Pair\n3. Update Value\n4. Remove Key\n5. Display Value by Key\n6. Dictionary Methods\n7. Exit")
    n=int(input("Enter your choice:"))
    if n==1:
        print_student(student)
    elif n==2:
        add_key_value(student)
    elif n==3:
        update_value(student)
    elif n==4:
        remove_key(student)
    elif n==5:
        display_key_value(student)
    elif n==6:
        dictionary_methods(student)
    elif n==7:
        break

