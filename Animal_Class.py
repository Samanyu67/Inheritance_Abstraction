from abc import ABC, abstractmethod

class Animal(ABC):
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print("I can Walk")

class Snake(Animal):
    def move(self):
        print("I can Slither on the floor")

class Horse(Animal):
    def move(self):
        print("I can gallop")

class Bird(Animal):
    def move(self):
        print("I can fly")

H = Human()
H.move()

S = Snake()
S.move()

HO = Horse()
HO.move()

B = Bird()
B.move()