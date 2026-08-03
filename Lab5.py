import pygame
import random
import time

pygame.init()
screen = pygame.display.set_mode((800,800))
isRunning = True

Count = 10

dt = 0
startTime = 0

class Particles:
    def __init__(self):
        self.position = pygame.Vector2(random.uniform(0,800), random.uniform(0,800))
        self.velocity = pygame.Vector2(random.uniform(-0.1,0.1),random.uniform(-0.1,0.1))

    def update(self):
        sunDirection = pygame.Vector2.normalize(pygame.Vector2(400,400) - self.position)
        sunDistance = pygame.Vector2.distance_to(pygame.Vector2(400,400), self.position)
        self.velocity += ((sunDirection / (sunDistance ** 2)) * 10)
        self.position += self.velocity
        

ParticlesArray:list[Particles] = []
for i in range(Count):
    ParticlesArray.append(Particles())



##############--------------Class stuff--------------##############

class Robot:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"I am {self.name}"

r1 = Robot("Robo")
print(r1.introduce())

'''
1. What is the class name? -- Robot
2. What is the object name? -- r1
3. Which value is an attribute? -- name
4. Which function is a method? -- introduce
5. What is printed? -- "I am Robo"
'''
print()

class Sensor:
    def __init__(self, sensor_type, distance):
        self.sensor_type = sensor_type
        self.distance = distance

s = Sensor("LiDAR", 5.0)
print(s.sensor_type, s.distance)

'''
1. When is `__init__` called? -- when a new object is created
2. What values are stored in `s`? -- data and behavior

'''
print()

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):  
    pass

dog = Dog("Buddy")
print(dog.name)
print(dog.speak())

'''
1. Which class is the parent class? -- Animal
2. Which class is the child class? -- Dog
3. Why can `dog` use both `name` and `speak()`? -- because the class "Dog" is a sub-class of Animal which has function "speak" and attribute "name"
'''
print()

class Animal2:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog2(Animal2):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "Woof!"

dog = Dog2("Buddy", "Golden Retriever")
print(dog.name)
print(dog.breed)
print(dog.speak())
'''
1.State what super().__init__(name) does. -- call __init__ of the parent class, allowing the sub-class to also inherits the variable
2.Identify the overridden method. -- dog.speak() overwrite the speak function in the Animal class. This is why speak() function output "woof!" instead of "..."
3.How would you define a Cat child class whose speak() method returns "Meow!"? -- create an Animal sub-class and replace the return value in speak()
4.What is the output from the three print() statements in the code above? -- Buddy, Golden Retriever, Woof!
'''
print()

class Account:
    def __init__(self):
        self.owner = "Alice"        # public
        self._branch = "ลาดกระบัง"   # protected-style by convention
        self.__balance = 1000        # private-style (name mangling)

a = Account()
print(a.owner)
print(a._branch)
# print(a.__balance)  # What happens if this line is enabled?
'''
1.Which attribute is intended for ordinary public access? -- owner
2.Why should _branch normally not be accessed directly outside the class? -- "_" in front of a variable name mark a private vriable
3.Why does a.__balance raise an error? -- "__" indicates a name mangling and is thus rename to "_Account__balance" instead, 
                                            so print(a.__balance) should be print(a._Account__balance)
'''
print()

class Shape:
    def __init__(self, shape_id):
        self.__id = shape_id

    @property
    def id(self):
        return self.__id

shape = Shape(7)
print(shape.id)
'''
1.What is printed? -- "7"
2.Why is shape.__id not the normal way to access the value? -- because "__" indicates a mangled name and need to be access with @property or "_Shape__id"
3.Explain how @property lets users read a value without calling a method. -- it turns a hidden method into a smart getter
'''
print()

class Dog3:
    def speak(self):
        return "Woof!"

class Cat3:
    def speak(self):
        return "Meow!"

def make_animal_speak(animal):
    print(animal.speak())

make_animal_speak(Dog3())
make_animal_speak(Cat3())
'''
Why does the same function work with both a Dog and a Cat? -- function make_animal_speak takes the class as an input and call a speak function, 
                                                                and is the same as calling Dog.speak or Cat.speak
'''
print()

class Shape2:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

class Circle(Shape2):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2
'''
1.What happens if Shape2().area() is called? -- error is raise with "Subclasses must implement area()" as an output
2.Why does Circle provide its own area() method? -- overwrite the unimplemented function in Shape2 class
3.Is Shape2() technically instantiable in this example? Explain the difference between an abstract-like convention and a formal abc.ABC abstract class. 
                            -- Yes, Abstract-like can be instantiate freely and error can arrived later, and Formal Enforce rule at instantiate time.
'''
print()

class Shape3:
    _count = 0

    def __init__(self, name):
        self._name = name
        self.__id = Shape3._count
        Shape3._count += 1

    @property
    def id(self):
        return self.__id

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def label(self):
        return f"{self._name}#{self.id}"

shape = Shape3("Shape")
print(shape.label())

class Rectangle(Shape3):
    def __init__(self, width, height):
        super().__init__("Rect")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rectangle = Rectangle(4, 6) #output as 24 from 4 * 6
print(rectangle.label())
print(rectangle.area())

class Square(Rectangle):
    def __init__(self, side):
        #note to self - __init__ take side and the call a super init to create a Rectangle with equal side
        super().__init__(side, side)
        self._name = "Square"

square = Square(5)
print(square.label())
print(square.area()) #output as 25 from 5 * 5
print()

Shape3._count = 0

def make_shape(kind, *args):
    try:
        if kind == "rect":
            return Rectangle(*args)
        elif kind == "square":
            return Square(*args)
        else:
            raise TypeError("unknown kind")
    except TypeError as error:
        print("error:", type(error).__name__)
        return None

rectangle = make_shape("rect", 2, 3)
square = make_shape("square", 4)
unknown = make_shape("triangle", 1, 2)
new_square = make_shape("square", 5)

print(rectangle.label())
print(square.label())
print(unknown)
print(new_square) # -- square object is create
print()

def total_area(shapes):
    return sum(shape.area() for shape in shapes)

items = [
    make_shape("rect", 2, 3),
    make_shape("square", 4),
    make_shape("triangle", 1, 2),
]

shapes = [shape for shape in items if shape is not None]
print([shape.label() for shape in shapes])
print("Total:", total_area(shapes))
#output: error: TypeError, ['Rect#3', 'Square#4'], Total: 22
##############--------------Class stuff--------------##############


while isRunning:
    screen.fill("black")
    pygame.draw.circle(screen, "red", pygame.Vector2(400,400), 10)
    startTime = time.time()

    for i in range(Count):
        ParticlesArray[i].update()
        pygame.draw.circle(screen, "white", ParticlesArray[i].position, 3)

    pygame.display.flip()

    #quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False

    dt = time.time() - startTime

pygame.quit()