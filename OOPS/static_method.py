"""
static method : a static method is a method bound to a class rather than 
                an instance of the class. It does not take self or cls as
                its argument and is used when some behavior is related to 
                the class but does not need access to instancee or class data.

"""

class bankAccount:
    bankName = "Jammu & Kashmir Bank" 
    interestRate = 7.5
    def __init__(self , accountHolderName , balance):
        self.accountHolderName = accountHolderName
        self.balance = balance

    def deposit(self , amount):
        if amount > 0:
            self.balance += amount 
            print(f"Dear customer {self.accountHolderName}, your account is credited by {amount}. Your new balance is {self.balance} \n")
        else:
            print("Deposit amount must be positive \n")

    def withdraw(self , amount):
        if amount > 0 and amount <=self.balance:
            self.balance -= amount
            print(f"Dear customer {self.accountHolderName}, your account is debited by {amount}. Your new balance is {self.balance} \n")
        else:
            print("Invalid withdrawal amount \n")
        print(f"Dear customer {self.accountHolderName}, your current balance is {self.balance} \n")

    #class method
    '''
    Class methods are methods that are bound to the class and not the 
    instance of the class. They can access and modify class variables, 
    but they cannot access instance variables. They are defined using 
    the @classmethod decorator and take the class itself as the first 
    argument (cls) instead of an instance of the class (self).
    '''
    @classmethod
    def changeInterestRate(cls , newRate):  #class method can access class variables and modify them. It takes the class itself as the first argument (cls) instead of an instance of the class (self).
        cls.interestRate = newRate
        print(f"Interest rate has been changed to {cls.interestRate}% \n")

    #static method
    '''
    Static methods are methods that belong to a class rather than an 
    instance of the class. They do not have access to the instance 
    (self) or class (cls) variables. They are defined using the @staticmethod 
    decorator and can be called on the class itself without creating an 
    instance of the class.
    '''
    @staticmethod  
    def calculateSimpleInterest(principal , time):
        interest = (principal * bankAccount.interestRate * time) / 100
        return interest

acc1 = bankAccount ("Abrar", 10000000)
acc2 = bankAccount ("Ali", 500000)

#instance methods use
acc1.deposit(50000)
acc2.withdraw(10000)

#class method use
bankAccount.changeInterestRate(8.0)

#static method use
interest = bankAccount.calculateSimpleInterest(10000 , 2)
print(f"Simple interest for principal {10000} and time {2} years at interest rate {bankAccount.interestRate}% is {interest} \n")