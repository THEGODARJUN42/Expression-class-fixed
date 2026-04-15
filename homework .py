class Expresion:

    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def add_numbers(self):
        result = self.num1 + self.num2 + self.num3
        print("The sum is:", result)

obj1 = Expresion(10, 20, 30)
obj2 = Expresion(5, 15, 25)

obj1.add_numbers()
obj2.add_numbers()
    