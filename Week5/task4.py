class animal:
    def sound(self):
        print("Animal Sound")

class dog(animal):
    def sound(self):
        print("Dog Barking")

d1=dog()
d1.sound()
a1=animal()
a1.sound()
print("\nSame method call on different objects:")
for obj in [animal(),dog()]:
    obj.sound()