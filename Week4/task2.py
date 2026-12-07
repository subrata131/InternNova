try:
    n = int(input("Enter First Number: "))
    m = int(input("Enter Second Number: "))
    print("Result:",n/m)
except ValueError:
    print("Please enter valid integers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")


try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
    file.close()
except FileNotFoundError:
    print("Error: File not found.")