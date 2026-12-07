# __balance is a private variable, it cannot be accessed directly from outside the class. Instead, we provide a public method get_balance() to retrieve the balance.
# _balance is a protected variable, it can be accessed from outside the class but it is not recommended to do so. It is intended to be used only within the class and its subclasses.
# balance is a public variable, it can be accessed from outside the class.

class account:
    def __init__(self,owner,balance):
        self.owner=owner
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"Deposited {amount}. New balance is {self.__balance}")
        else:
            print("Deposit amount must be positive")

    def withdraw(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdrew {amount}. New balance is {self.__balance}")
        else:
            print("Invalid withdrawal amount")

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return f"Account owner: {self.owner}, Balance: {self.__balance}"

acc1 = account("John Doe", 5000)
print(acc1.owner)  # Output: John Doe
print(acc1.get_balance())  # Output: 5000
print(acc1)  # Output: Account owner: John Doe, Balance: 5000

acc1.__balance = 10000  # This will not change the actual balance
print(acc1.get_balance())  # Output: 5000

acc1._account__balance = 10000  # This will change the actual balance but it is not recommended to do so 
print(acc1.get_balance())  # Output: 10000

acc1.deposit(2000)  # Output: Deposited 2000. New balance is 12000
acc1.withdraw(3000)  # Output: Withdrew 3000. New balance is 9000