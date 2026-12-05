a=int(input("Enter a number: "))
try:
    result =10/a
    print("Result is:",result)
except ZeroDivisionError:
    print("Division by zero is not allowed")
except TypeError:
    print("Invalid input. Please enter a number.")
finally:
    print("Execution completed.")