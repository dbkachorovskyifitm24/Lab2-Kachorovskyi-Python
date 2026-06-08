import math

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Вектор({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __abs__(self):
        return math.hypot(self.x, self.y)

def main():
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    v3 = Vector(3, 4)

    print(f"str(): {str(v1)}")
    print(f"repr(): {repr(v1)}")
    print(f"Додавання (+): {v1 + v2}")
    print(f"Віднімання (-): {v1 - v2}")
    print(f"Порівняння (==): {v1 == v3}")
    print(f"Модуль (abs): {abs(v1)}")

if __name__ == "__main__":
    main()