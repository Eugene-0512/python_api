class  animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
    def make_sound(self, sound):
        print(f"{self.species} {self.name}, is a {self.age} years old, and says: {sound}")


cat1 = animal("Max", "cat", "10")
cat1.make_sound("meow at night")

dog1 = animal("Han", "dog", "5")
dog1.make_sound("wof")



class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calc(self):
        return self.width * self.height

rect1 = Rectangle(5, 5)
print(f"Rectangle area is:", rect1.calc())

rect2 = Rectangle(7,8)
print(f"Rectangle area is:", rect2.calc())


class Math:
    @staticmethod
    def add(a, b):
        return a + b

add1 = Math.add(5, 6)
print(add1)