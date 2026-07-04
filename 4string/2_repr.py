# see https://www.geeksforgeeks.org/python/python-__repr__-magic-method/
# Try to give many examples of using the __repr__ dunder method in Python,
# which is a special method that is used to define the string representation of an object.

#__repr__: it's to show the technical details of the object


#EXample --1--
class GFG:
    def __init__(self,f_name,m_name,l_name):#auto give the value to the object
        self.f_name =f_name #attributs of the class to give the value to the object
        self.m_name=m_name
        self.l_name=l_name
        
    def __repr__(self):
        return f'GFG("{self.f_name}","{self.m_name}","{self.l_name}")'#repr --> shows  pair of quotes mean this ''
    
    
gfg =GFG("Geek","For","Geeks")
print("\nEXample ---1-- ")
print(repr(gfg))


#diffrence between __str__ and  __repr__: __str__ is for human  clear ana 
# readable output and __repr__ is for devloper to shwo the techanical details in output 


#Example --2---
class GFG:
    def __init__(self,name):
        self.name =name
        
    def __str__(self):
        return f'Name is {self.name}'
    
    def __repr__(self):
        return f'GFG(name={self.name})'
    
obj =GFG('GeeksForGeeks')

print("\nEXample ---2-- ")
print(obj.__str__())#display the friendly output
print(obj.__repr__())#display debugging output like name class why show me name class because this is the technical details of the object and this is what the devloper need to know about the object
#example we define subclass a tuple called MyTuple



#Example --3--
class MyTuple(tuple):
    def __str__(self):
        return f"MyTuple({super().__str__()})"
    
    def __repr__(self):
        return f"MyTuple({super().__repr__()})"
    
    
mt=MyTuple((1,2,3))
print("\nEXample ---3-- ")
print(mt.__repr__())
print(mt.__str__())

#This example show us also diffrent between  str and repr 
#Exaple --4--
class Book:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
         
    def __str__(self):
        return f"{self.title} by {self.author},{self.pages} pages"#this will show you a clean and readable output without quotes and all the technical details of the object
    
    def __repr__(self):
        return f"Book('{self.title}','{self.author}','{self.pages}')"#this will show you quotes and all the technical details of the object
    
book1 =Book("The Hitchhiker's Guide to the Galaxy","Douglas Adams",224) 
print("\nEXample ---4-- ")
print("Using str():",str(book1))
print("Using repr(): ", repr(book1))
    
    


#Example --5--
class Color:
    def __init__(self,suffix):
        self.suffix=suffix
        self.title =f"Golden {suffix}"
        
    def __repr__(self):
        return f"Color('{self.suffix}')"
        
c1 =Color("Yellow")

c2=eval(repr(c1))
#
# repr(c1) converts the object into a string that can recreate the object to print it or use it
# eval() turns that string back into an object again
#eval() is a Python function that takes a string and runs it as Python code, then returns the result.

print("\nEXample ---5---")
print("c1.title: ",c1.title)
print("c2.title: ",c2.title)
print(type(c2))