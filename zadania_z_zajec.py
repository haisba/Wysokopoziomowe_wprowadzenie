def calculate_area(width, height):
    return width * height


w = 10
h = 5

area = calculate_area(w, h)
print(area)

#OOP
class Cat:

    def __init__(self, name):
        self.name = name

    def bark(self):
        print(self.name + " says mow!")


cat = Cat("Gar")
cat.bark()

#map
def add(a, b):
    return a + b


numbers = [1, 2, 3, 4]

#lambda - mala anonimowa funkcja bez nazwy
result = list(map(lambda x: x * 2, numbers))

print(result)


#filter
numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

print(even)
