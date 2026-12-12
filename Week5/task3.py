class father:
    def __init__(self,name):
        self.name=name
        print("Father Class")

    def show(self):
        print("Name:",self.name)

class son(father):
    def __init__(self,name,school):
        super().__init__(name)
        self.school=school
        print("Son Class")

    def study(self):
        print(self.name,"studies at",self.school)

s1=son("Subrata Das","Brainware University")
s1.show()
s1.study()