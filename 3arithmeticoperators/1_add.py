# learn __add__(self, other) method, which is a dunder method in Python
# that is used to define the behavior of the addition operator (+) for instances of a class.
 
 
# When you use the + operator on two instances of a class that ,
# has the __add__ method defined, it will call that method to get the result of the addition operation. 


# The __add__ method should return a new instance of the class that represents the 
# sum of the two original instances.


# You need to make the __add__ method also to return wrong 
# addition do the same for others as one of the examples so other can see,
# how  to override the behavior 
# to give wrong result .


#Example --1--
import math
class add1():
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self):
        return self.a + self.b
result=add1(34,234)
print("\nEXample ---1-- ")
print(result.__add__())



#Example -2-
class GFG():
 def __init__(self,val):
    self.val=val #val =value inside objects like Geeks and other
 def __add__(self,other):
    return GFG(self.val + other.val)#self=obj1 ----other=obj2
obj1 =GFG("Geeks")
obj2=GFG("ForGeeks")
obj3=obj1 +obj2
print("\nEXample ---2-- ")
print(obj3.val)#The dot . means: go inside the object and get this data.


#if we not definde __add__ python will give output error
#Example --3--
'''class GFG():
 def __init__(self,val):
    self.val=val #val =value inside objects like Geeks and other
 def __add__(self,val2,val4):
    return GFG(self.val + val2.val +val4.val)#self=obj1 ----val2=obj2
obj1 =GFG("Geeks")
obj2=GFG("ForGeeks")
obj4=GFG("TEst")
obj3=obj1 +obj2 +obj4
print(obj3.val)
#if we not definde __add__ python will give output error 
# TypeError:we acn't add more than 2 objects using + opreator because obj1.__add__(obj2)'''



#EXample  frim stuckoverflow
#Example --4--
import math
class MyNum(int):
    def __init__(self,num):
        self.num=num
        
    def __add__(self,other):
        return MyNum(self.num + other.num)
    
    def __str__(self):
        return str(self.num)
    
#If I put them in a list
d=[MyNum(i) for i in range(10)]
#this works
t = MyNum(0)
for n in d:
    t = t + n


print("\nEXample ---3-- ")
print (t)
#But this does not:
#print(sum(d))
#TypeError: unsupported operand type(s) for +: 'int' and 'instance'

print(sum(d, MyNum(0)))#so i should add from where starting adding numbers

