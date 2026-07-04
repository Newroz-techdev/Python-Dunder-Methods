# see https://www.geeksforgeeks.org/python/str-vs-repr-in-python/ 
# but try to explain in your own words the difference 
# between __str__ and __repr__ dunder methods in Python, and how they 
# are used to provide string representations of objects.


# Try to give a lot of examples of using the __str__  dunder methods 
# in Python, and how they can be used to provide different string representations 
# of the same object for different purposes.


# You need to build the feeling not only copy and paste 

#Example --1--
s='Hello,Geeks'
print("\nEXample ---1-- ")

#str
print(str(s))
print(str(2.0/11.0))   # str -->  don't show quotes

#repr
s='Hello,Geeks'
print(repr(s))  #repr --> shows  pair of quotes mean this ''
print(repr(2.0/11.0))

#str --> for human hide technical details
#repr --> devloper  show techinacal details



#Example --2--
import datetime
today =datetime.datetime.now()

print("\nEXample ---2-- ")
print(str(today))#This is clean and easy to read.
print(repr(today))#for debugging /It shows how Python really stores the object.



#EXample --3--
class Complex:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag
        
    def __repr__(self):
            return 'Rational(%s,%s)' %(self.real,self.imag)
        
    def __str__(self):
        return '%s +i%s' % (self.real ,self.imag)
    
t =Complex(10,20)   
print("\nEXample ---3--- ")
print(str(t))
print(repr(t))  


'''the code creat class Complex represent a complex
number(a number  with a real part  and an imaginary part 10 +20i)

 _-repr__:returns a technical string formatted as  retiona;(real,imag) for devloper
 
 __str__:returns a use - friendly math format text :real + image /Goal: Maximum readability and clean styling.'''
  