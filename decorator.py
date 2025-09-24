'''
def num1():
    return int(input("Enter a number: "))

def num2():
    return int(input("Enter a number: "))


def add():
    return num1() + num2()

print(add())


def Username(name):
    
    def myinner(y):
        return name(y).upper()
    return myinner

@Username
def myfunction(x):
    return f"Hello {x}"
print(myfunction("MacQueen"))
'''

def changecase(n):
    def namecase(func):
        def myinner():
            if n == 1:
                a = func().lower()
            else:
                a = func().upper()
            return a
        return myinner
    return namecase

@ changecase(-1)
def myfunction():
    return "Hello MacQueen"

print(myfunction())
