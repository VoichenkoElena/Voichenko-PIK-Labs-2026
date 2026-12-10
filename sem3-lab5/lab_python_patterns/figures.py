from abc import ABC, abstractmethod
import math

class Figure(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def volume(self):
        pass

class Cube(Figure):
    def __init__(self, side):
        if side <= 0: raise ValueError("Сторона > 0")
        self.side = side
    def area(self): return 6 * self.side ** 2
    def volume(self): return self.side ** 3

class Cone(Figure):
    def __init__(self, radius, height):
        if radius <= 0 or height <= 0: raise ValueError("Значения > 0")
        self.radius = radius
        self.height = height
    def area(self):
        l = math.sqrt(self.radius**2 + self.height**2)
        return math.pi * self.radius * (self.radius + l)
    def volume(self):
        return (1/3) * math.pi * (self.radius**2) * self.height