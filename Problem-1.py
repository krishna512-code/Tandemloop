 
# Problem-1: Create a small calculator which performs operations such as Addition, Subtraction, Multiplication and Division using class.
#   Calculator inputs :> ‘a’, ‘b’ and ‘type of operation’
#   Datatype :> ‘a’ = double, ‘b’ = double, ‘type of operation’ = string

class Calculator:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation.lower()

    def calculate(self):
        if self.operation in ("add", "+"):
            return self.a + self.b
        elif self.operation in ("subtract", "-"):
            return self.a - self.b
        elif self.operation in ("multiply", "*"):
            return self.a * self.b
        elif self.operation in ("divide", "/"):
            return "Error: Division by zero" if self.b == 0 else self.a / self.b
        else:
            return "Invalid operation"

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operation (add, subtract, multiply, divide): ")
print("Result:", Calculator(a, b, op).calculate())
