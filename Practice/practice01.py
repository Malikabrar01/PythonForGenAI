def faltuFunction():
    print("This is a faltu function that does nothing useful.")




def my_addition(*num):  #to accept any number of arguments (args)
    result=sum(num)
    print(result)

my_addition(10,20,30,40,50)


def addition(**values): #to accept any number of keyword arguments (kwargs)
    for key, value in values.items():
        print(f"{key}: {value}")

addition(first=10, second=20, third='cat')