
class Calculator:
    def addition(self, a, b):
        c = a + b
        print(f"Addition: {a} + {b} = ", c)

    def subtraction(self, a, b):
        c = a - b
        print(f"Subtraction: {a} - {b} = ", c)

    def multiplication(self, a, b):
        c = a * b
        print(f"Multiplication: {a} * {b} = ", c)

    def division(self, a, b):
        c = a / b

        print(f"Division: {a} / {b} = ", c)


if __name__ == '__main__':
    obj = Calculator()
    obj.addition(10, 20)
    obj.subtraction(10, 2)
