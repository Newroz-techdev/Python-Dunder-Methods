# Learn from __pos__(self) method, which is a dunder method in Python that is used to define the behavior
# of the unary positive operator (+) 

# for instances of a class. When you use the + operator on an instance of a class 
# that has the __pos__ method defined,
# it will call that method to get the result of the positive operation. 

# The __pos__ method should return a new instance of the class that represents the positive value of the original instance.
#__pos__ we use just  to don't make the code crash when we write  sign (+)front of our variable
 
 
#Example
class pos1():
    def __init__(self,value):
        self.value=value
    def __pos__(self):
        return pos1(+self.value)
    def __repr__(self):
        return f"pos1({self.value})"
print(+pos1(99))
    