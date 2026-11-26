class Square:
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a * self.a

    def perimeter(self):
        return 4 * self.a


square1 = Square(4)
square2 = Square(6)
for square in [square1, square2]:
    print(f'Square with side {square.a}:')
    print(f'Area is {square.area()}, Perimeter is {square.perimeter()}')
