list=[20,30,40,50]
def print_list(n):
    print(n)

def add(n):
    list=int(input("Enter a number to add to the list:"))
    # li=[list]
    n.append(list)

def update(n):
    index=int(input("Enter the index of the element to update:"))
    new_value=int(input("Enter the new value:"))
    n[index]=new_value

def remove(n):
    index=int(input("Enter the index of the element to remove:"))
    n.pop(index)

def sort(n):
    n.sort()    


while True:
    print("===List Operations===")
    print("1. Print List\n2. Add Element\n3. Update Element\n4. Remove Element\n5. Sort List\n6. Exit")
    n=int(input("Enter your choice:"))
    if n==1:
        print_list(list)
    elif n==2:
        add(list)
    elif n==3:  
        update(list)
    elif n==4:
        remove(list)
    elif n==5:
        sort(list)
    elif n==6:  
        break



