# Learn from __neg__(self) method, which is a dunder method in Python that is used to define 
# the behavior of the unary negation operator (-) for instances of a class.

# When you use the '-' operator on an instance of a class that has the __neg__ method defined,
# it will call that method to get the result of the negation operation.



#Example --1--
class Number:
    def __init__(self, value):
        self.value = value

    def __neg__(self):
        return Number(-self.value)

    def __repr__(self):
        return f"Number({self.value})"
print("\nEXample ---1-- ")
print(-Number(4))



#Example --2--
'''class Num():
    def __init__(self,value):
        self.value=value
print(-Num(5))'''
#whitout __neg__ method, it will not work and give an error because 
# the '-' operator does not know how to handle instances of the Number class.

# By defining the __neg__ method, we can specify that when the '-' operator is used on an
# instance of the Number class, it should return a new instance of the Number class with
# the value negated.

#with __neg__ method, just avoid crashing code when we write '-' front of our objects.



#Example --3--
class Num():
    def __init__(self, value):
        self.value = value
    def __neg__(self):
        return Num(-self.value)
print("\nEXample ---3-- ")
print(-Num(5))
#Since you didn't define __repr__(), Python doesn't know how you want the object
# displayed, so it shows the default representation:
# output will be like this --> <__main__.Num object at 0x7f8b8c8c8c8c>
#so we need add a __repr__ method to get a more readable output.




#Example --4--
class Num():
    def __init__(self,value):
        self.value=value
    def __neg__(self):
        return Num(-self.value)
    def __repr__(self):
        return f"Num({self.value})"
print("\nEXample ---4-- ")
print(-Num(5))




#Example --5--
class Number:
    def __init__(self, value):
        self.value = value

    def __neg__(self):
        return -self.value


num = Number(5)#Here object and this made __neg__ work  and avoid crashing my program and made it use '-' front of object
print("\nEXample ---5-- ")
print(-num)


#summory:
# __pos__() → defines what happens for +object
#__neg__() → defines what happens for -object