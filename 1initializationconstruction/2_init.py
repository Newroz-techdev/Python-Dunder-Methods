# Newroz please complete for dunder method called __init__

# see https://www.geeksforgeeks.org/python/__init__-in-python/

# You see how in  the Person class you have orverriden the __init__ method from  the object class and did you own 
# You don't need to inherit from object in Python 3, but it is a common practice to do so for clarity and compatibility with Python 2. The __init__ method is a special method in Python that is called when an instance of a class

#what mean __init__:is an automatic setup tool that assigns starting details 'attributies' to  a new object the moment you creat it.
#without using '__init__ ' you will repeat details and methods and properties many time
#First thing let's made program without 

#Example --1--
class Person:
    pass

person1 = Person()
person1.name = "Ali"
person1.age = 20
person1.city = "Duhok"

person2 = Person()
person2.name = "Sara"
person2.age = 25
person2.city = "Hawler"

person3 = Person()
person3.name = "John"
person3.age = 30
person3.city = "London"
#you see how repet attributes for each object and this is not good way mean 
# if we have 100 object we should write 100 times name,age,city and this is 
# not good way to do it so we use __init__ method to avoid this problem

print(person1.name, person1.age, person1.city)
print(person2.name, person2.age, person2.city)
print(person3.name, person3.age, person3.city)

#ANd now with __init__ method (constructor)
#ُExample --2--
class Person(): 
    def __init__(self,name,age):
        self.name=name
        self.age=age
    '''self it's like placeholder for object
        
    If:
    a = Person("Ali", 20)
    then:
    self.name = name   ->   a.name = name
    self.age = age     ->   a.age = age
    
    We use self instead of writing the object name
    because Python automatically passes the object.
    '''

a = Person("max",30)#here first object we created
b = Person("Emilia",25)#secound object
print(a.name,a.age)
print(b.name,b.age)

# You see I did not define an __init__ method in the MyDefault1 class, so it will use the default __init__ method from the object class, which does nothing. 
# When you create an instance of the MyDefault1 class, it will call the default __init__ method, which does not initialize any attributes or values for the instance.
#  Therefore, when you create instances a and b of the MyDefault1 class, they will not have any attributes or values initialized, and they will be empty objects.

# I have defined an __init__ method in the MyDefault2 class, which will be called when an instance of the class is created. The __init__ method is responsible for initializing the instance with any necessary attributes or values. In this case, I have not initialized any attributes or values in the __init__ method, so it will simply print "Initializing MyDefault2 instance" when an instance of the class is created.
#Example --3--
class Dog(): # You don't need to inherit from object in Python 3, but it is a common practice to do so for clarity and compatibility with Python 2. The __init__ method is a special method in Python that is called when an instance of a class
   def __init__(self,name,breed="Mixed",age="2"):#when we write values here for each object like "mixed"and"2" if an object does not get its own breed or age, the program uses these values.
     self.name=name
     self.breed=breed
     self.age=age
     
a = Dog("buddy")
b = Dog("Max","Golden Retrever",5)
print("Buddy")#if we  don't give  the  object a name we can't give this information to it.we should write --> a.name
print(a.name,a.breed,a.age)
print(b.name,b.breed,b.age)
#Example --4--
class A:
    def __init__(self):
        print("A init called")
class B(A):
    def __init__(self):
     super().__init__()#mean go to the class(A) and  make  his __init__ work
     print("B init called")
obj=B()                                                                     
# Newroz please complete for dunder method called __init__  when you override the __init__ method in a class, you can initialize the instance with any necessary attributes or
# example Person class  from https://www.geeksforgeeks.org/python/__init__-in-python/
