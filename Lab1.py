#assignment 1
age = 25
height = 5.9
name = "Frien"
is_student = True
print(age, height, name, is_student)


print()
#assignment 2
truth = "Python programming is fun"
upper_truth = truth.upper()
replaced_truth = truth.replace("fun", "awesome")
print(upper_truth)
print(replaced_truth[0:6])
print(replaced_truth[7:18])
print(replaced_truth[19:21])
print(replaced_truth[22:29])


print()
#assignment 3
color = []
color.append("red")
color.append("green")
color.append("blue")
print(color)
color.append("yellow")
color.append("purple")
print(color)


print()
#assignment 4
animals = ["cat", "dog", "rabbit", "bird", "fish"]
animals.remove("cat")
print(animals)


print()
#assignment 5
numbers = [1,2,4,5,6]
numbers.insert(2, 3)
print(numbers)
numbers.insert(0, 0)
print(numbers)


print()
#assignment 6
cities = ["New York", "Los Angeles", 'Chicago', "Houston", "Phoenix"]
removed_cities = cities.pop()
print(removed_cities)
cities.pop(0)
print(cities)


print()
#assignment 7
score = [88, 92, 75, 89, 78]
score.sort()
print(score)
score.sort(reverse=True)
print(score)
named = ["Alice", "Bob", "Charlie", "David", "Eve"]
named.sort()
print(named)


print()
#assignment 8
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
fruits.remove("banana")
fruits.sort()
print(fruits)


print()
#assignment 9
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
print(letters[0:5])
print(letters[5:11])
letters = list(reversed(letters))
print(letters)


print()
#assignment 10
Student = {
     "name": "Frien",
     "age": 19,
     "grade": 4.01
}

print(Student)
Student["school"] = "kmitl"
del Student["grade"]
print(Student)
#==============================Side track ========================================

import pygame
import random
import time

pygame.init()
screen = pygame.display.set_mode((800, 800))

isRunning = True

particleCount = 10
gravity = 1
planetStrength = 1000

#time
dt = 0
startTime = 0

class Particle:
    position:pygame.vector2
    velocity:pygame.vector2
    acceleration:pygame.vector2

    def __init__(self, position, velocity, acceleration):
            self.position = position
            self.velocity = velocity
            self.acceleration = acceleration
    
    def updateParticle(self):
        self.position += self.velocity
        dirToPlanet = pygame.Vector2(400,400) - self.position
        self.velocity += pygame.Vector2(0, gravity * dt) + (dirToPlanet.normalize() * (planetStrength / self.position.distance_to(pygame.Vector2(400,400))) * dt)

        if self.position.y > 700:
            self.position.y = 700
            self.velocity.y *= -0.8


particlesArr:list[Particle] = []
for i in range (particleCount):
            #Init value for each particle
            pos = pygame.Vector2(random.uniform(0,800),random.uniform(0,300))
            vel = pygame.Vector2(0,0)
            acc = pygame.Vector2(0,0)
            #create a new list entry
            particlesArr.append(Particle(pos, vel, acc))

while isRunning:

    startTime = time.time()

    screen.fill("white")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False

    for i in range (particleCount):
        particle = particlesArr[i]
        pygame.draw.circle(screen, "red", particle.position, 5)
        particle.updateParticle()

    pygame.draw.circle(screen, "black", pygame.Vector2(400,400), 10)

    pygame.display.flip()

    dt = time.time() - startTime

pygame.quit()