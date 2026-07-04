# see __mul__(self, other)  in a way you override the implementation of the multiplication operator (*) for instances of a class. When you use the * operator on two instances of a class that has the __mul__ method defined, it will call that method to get the result of the multiplication operation. 
# The __mul__ method should return a new instance of the class that represents the product of the two original instances. 
# You can also override the behavior of the __mul__ method to return a wrong result, just like we did with the __add__ method in the previous example, 
# to show how you can change the behavior of operators in Python by overriding dunder methods.

# Always show how to override the behavior of the operator to give wrong result so other can see how to do it and learn from it.
# Explain you can override the behavior of the __mul__ method to return a wrong result, just like we did with the __add__ method in the previous example,
# to show how you can change the behavior of operators in Python by overriding dunder methods.
# Source - https://stackoverflow.com/q/70963308
# Posted by Philippe Hebert
# Retrieved 2026-07-02, License - CC BY-SA 4.0
#__mul__ : dondur methods it is for '*' multiplication objects  when  we write obj * obj the dunder methods will work and give result
#Example: --0--
class Mul():
    def __init__(self,num1):
        self.num1=num1
  
    def __mul__(self, other):
        return self.num1 * other.num1
obj1=Mul(2)
obj2=Mul(7)

result =obj1 * obj2
print("\nEXample ---0---")
print(result)



result =obj1 
print("\nEXample ---0---")
print(result)

'''this code wrong from stuckoverflow
class ClassMult:
   @classmethod
   def __mul__(cls, other):
     print(cls.__qualname__)
  
   @classmethod
   def __rmul__(cls, other):
    print(cls.__qualname__)

2 * ClassMult
'''
#He don't made object  to use it
#and he use @classmethod we don't need it in  this code
#What is @classmethod actually for?
#@classmethod is a decorator that makes the first parameter the class (cls) instead of an object (self).
#It lets you call the method directly on the class without creating an object.




class ClassMult1:
    def __init__(self,num):
        self.num=num
        
    def __mul__(self, other):
        print("__mul__ called   - for left multiplication")
        return self.num * other 
    
    def __rmul__(self, other):
        print("__rmul__ called  - for right multiplication")
        return self.num * other 
    
    def __sub__(self, other):
        return self.num - other

obj = ClassMult1(4)
print("\nEXample ---1---")

3 * obj## When the object is on the right side of *, Python calls __rmul__().(rmul mean right multiplication)
obj * 2 #when we write number  left side  of the __mul__ will work 
print("\n")
print(f" The number left object  multiplication result = {obj * 2}\n")
print(f" The number right object multiplication result = {3 * obj}")
print(f" the result of this ( obj - 3 * obj ) = {obj - 3 * obj }")
#Note we have for sum and sub also '__rsum__' and '__rsub__' without this my code willll don't work 