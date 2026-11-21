cset={10, 20,20, 30, 40}

def remove_duplicate(c):
    print("Set after removing duplicates:", c)

def add(c):
    num=int(input("Enter a number to add to the set:"))
    c.add(num)
    print("Set after adding:", c)

def remove(c):
    num=int(input("Enter a number to remove from the set:"))
    c.discard(num)
    print("Set after removing:", c)

def union(c):
    set2={50, 60, 70}
    print("Union of sets:", c.union(set2))

def intersection(c):
    set2={30, 40, 50}
    print("Intersection of sets:", c.intersection(set2))

def difference(c):
    set2={30, 40, 50}
    print("Difference of sets:", c.difference(set2))

while True:
    print("===Set Operations===")
    print("1. Remove Duplicates\n2. Add Element\n3. Remove Element\n4. Union\n5. Intersection\n6. Difference\n7. Exit")
    n=int(input("Enter your choice:"))
    if n==1:
        remove_duplicate(cset)
    elif n==2:
        add(cset)
    elif n==3:
        remove(cset)
    elif n==4:
        union(cset)
    elif n==5:
        intersection(cset)
    elif n==6:
        difference(cset)
    elif n==7:
        break