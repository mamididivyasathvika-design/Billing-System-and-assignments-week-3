class Calculator:
    def __init__(self):
        pass 

    def add(self,a,b):
        return a + b
    
    def subtract(self,a,b):
        return a - b
    
    def multiply(self,a,b):
        return a * b
    
    def division(self,a,b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Cannot divide by zero."
        
calc = Calculator()   

while True:
    print("---Calculator---")
    print("1. Addition")            
    print("2. Subtraction") 
    print("3. Multiplication")            
    print("4. Division")
    print("5. Exit")  
    
    choice = int(input("Choose an option (1-5): "))
    if choice == 5:
        print("EXIT")
        break 

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if choice == 1:
        print(f"Result: {calc.add(num1, num2)}")
    elif choice == 2:
        print(f"Result: {calc.subtract(num1, num2)}")
    elif choice == 3:
        print(f"Result: {calc.multiply(num1, num2)}")
    elif choice == 4:
        print(f"Result: {calc.division(num1, num2)}")
    else:
        print("Invalid choice! Please enter a number between (1-5).")                     
           

   