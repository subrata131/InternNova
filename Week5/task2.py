class people:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("People Name:",self.name)
        print("People Age:",self.age)

p1=people("Subrata Das",30)
p1.display()
p2=people("Rahul Sen",25)
p2.display()
print("Accessing attributes directly:",p2.name,p2.age)