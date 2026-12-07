with open('data.txt', 'w') as file:
    file.write("Hello, My name is Subrata Das")
    file.write("\nI am a student of B.Tech")


with open('data.txt', 'r') as file:
    content = file.read()
    print(content)  

with open('data.txt', 'a') as file:
    file.write("\nI am from Barasat, West Bengal") 

with open('data.txt', 'r') as file:
    content = file.read()
    print(content) 


