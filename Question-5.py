#Arithmetic Operations Using Multiple Inheritance in Python
class Calculation1:
    def Summation(self, a, b):
        return a + b
class Calculation2:
    def Subtraction(self, a, b):
        return a - b
class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        return a / b
num1 = float(input())
num2 = float(input())
calc = Derived()
add_result = calc.Summation(num1, num2)
sub_result = calc.Subtraction(num1, num2)
div_result = calc.Division(num1, num2)
print("Summation:", add_result)
print("Subtraction:", sub_result)
print("Division:", div_result)