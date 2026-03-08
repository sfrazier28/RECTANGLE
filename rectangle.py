#Simone Frazier CIS261 Rectangle Lab
class Rectangle:
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width

    def perimeter(self):
        return 2 * (self.height + self.width)

    def print_rectangle(self):
        for i in range(self.height):
            for j in range(self.width):
                if i == 0 or i == self.height - 1 or j == 0 or j == self.width - 1:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()


print("Rectangle Calculator")

while True:
    height = int(input("\nHeight: "))
    width = int(input("Width: "))

    rect = Rectangle(height, width)

    print("Perimeter:", rect.perimeter())
    print("Area:", rect.area())
    print()

    rect.print_rectangle()

    choice = input("\nContinue? (y/n): ")
    if choice.lower() != 'y':
        break