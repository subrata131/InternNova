tuples=(10, 20, 30, 40)

def by_index(t):
    index=int(input("Enter the index of the element to print:"))
    print(t[index])

def slice(t):
    start=int(input("Enter the start index:"))
    end=int(input("Enter the end index:"))
    print(t[start:end])

def length(t):
    print(len(t))

def basic_operations(t):
    print("Sum:", sum(t))
    print("Max:", max(t))
    print("Min:", min(t))

while True:
    print("===Tuple Operations===")
    print("1. Print Element by Index\n2. Slice Tuple\n3. Length of Tuple\n4. Basic Operations\n5. Exit")
    n=int(input("Enter your choice:"))
    if n==1:
        by_index(tuples)
    elif n==2:
        slice(tuples)
    elif n==3:
        length(tuples)
    elif n==4:
        basic_operations(tuples)
    elif n==5:
        break