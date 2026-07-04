# see __mode__(self, other) method, which is a dunder method in Python that 
# is used to define the behavior of the modulus operator (%) for instances of a class. 


# When you use the % operator on two instances of a class that
# has the __mod__ method defined, it will call that method to get the result of the modulus operation. 


# The __mod__ method should return a new instance of the class that
# represents the remainder of the division of the two original instances.

#Example
class Mod():
    def __init__(self,fnum):
        self.fnum=fnum
    def __mod__(self, other):
        return Mod(self.fnum % other)
num1=Mod(140)
num2=num1 % 3
print(num2.fnum)