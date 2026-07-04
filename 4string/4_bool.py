# Look online to know more so never give up and try you best to understand the concept 
# and try to explain it in your own words, and give many examples to show how it works in practice.


# Try to give many examples of using the __bool__ dunder method in Python, 
# which is a special method that is used to define the boolean value of an object.


# The __bool__ method should return a boolean value (True or False) that represents 
# the truthiness of the object.


#This example without '__bool__' python can't give false for '0' or any
# value in object that give 'False' because didn't understand wich zero 
# and wich value give 'False' so it give 'True' for all objects because all 
# objects are considered 'True' in python except for 'None', 'False', '0', '0.0', '0j',
# 'Decimal(0)', 'Fraction(0, 1)', and empty sequences and collections (like '', (), [], {}, set(), range(0)).

#Example --1--
class Check():
    def __init__(self,num):
        self.num=num

a=Check(10)
b=Check(0)

print("\nEXample ---1---")
print(bool(a))
print(bool(b)) 


#with __bool___
#Example --2--

class Check2():
    def __init__(self,num1):
        self.num1=num1
        
    def __bool__(self):
        return bool(self.num1)
    
c=Check2(0)#Now will give us 'False' because '__bool__' method made python understand that the value of num1 is '0'
print("\nEXample ---2---")

print(bool(c))


#Example --3--

class Even():
 def __init__(self,num):
        self.num=num
        
 def check_even(self):
     if (self.num %2 ==0):
         return True
     else:
         return False
     
 def __bool__(self):
    return bool(self.check_even()) #This will return 'True' if the number is even and  ''False' if the number is odd

obj1=Even(10)
obj2=Even(3)
print("\nEXample ---3---")
print(bool(obj1))
print(bool(obj2))