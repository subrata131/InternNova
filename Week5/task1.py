class student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def display(self):
        print("Student Name:",self.name)
        print("Student Mark:",self.mark)


s1=student("Subrata Das",90)
s1.display()
s2=student("Sulav Munian",89)
s2.display()