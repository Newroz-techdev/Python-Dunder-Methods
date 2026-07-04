# see https://www.geeksforgeeks.org/python/difference-between-__eq__-vs-is-vs-in-python/
#How i can compare objects ? we should use __eq__ dunder methods
#What mean __eq__ : it is compare two values of objects in class 




#Example --1--
x= [1,2]
y=[1,2]
z=y
#The diffrent between  = and ==
# = change the value of any variable like make z same y and made it same location memory(same adress)
#== checks is the both variable have same value and give True if same and give False if not

#comparisons
print("\nEXample ---1---")
print("x==y :" ,x==y)
print("z==y :", z==y)

#location in memory
print("Location of x is",  id(x))
print("Location of y is",  id(y))
print("Location of z is", id(z))#z have same location of y in memory cause we wrote z=y now  they are one

# if i write y=x
y=x
print("Location of y",id(y))




#Example --2--
class Student:
    def __init__(self,name):
        self.name=name
divyansh=Student("Divyansh")
shivansh=Student("Divyansh")
print("\nEXample ---2---")
print("divyanash == shivansh:" ,(divyansh==shivansh))#it will give 'false' cause python can't compare objects  without __eq__ because Python would compare their memory addresses, not their names.




#Example --3-- using __eq__
class Student2:
    def __init__(self,name):
        self.name=name
        
    def __eq__(self, other):#Now if we write == this dunder methods willl work and made python compare the value of objects
       result= other.name==self.name
       return result
   
div=Student2("Div")
shi=Student2("Div")
print("\nEXample ---3---")
print("div == shi =", div==shi)




#Example --4--
class Student3:
    def __init__(self,name):
        self.name = name
        
    def __eq__(self,other):
       if isinstance(other,Student3):
           #isintance mean what type  isintance(1,int) =True
           #we write if isinstance(other,Student3) to compare the name of both class is same or no mean  Student3 same Teacher it gie false cause  not same
           if other.name == self.name:
               return True
       return False  
   
class Teacher:
    def __init__(self,name):
        self.name=name
    def __eq__(self,other):
       if isinstance(other,Teacher):
           if other.name==self.name:
               return True
       return False  
div2=Student3("div")
shi2=Teacher("div")#give false cause they are diffrent type Student3 not same name of Teacher
print("\nEXample ---4---")
print("div2 == shi2:" ,(div2==shi2))




#Example--4--
#Here compare without __eq__ it will compare the location of objects it is same or no
class Teacher:
    def __init__(self, last_name):
        self.last_name = last_name
  



class Student2:
    def __init__(self, name):
        self.name = name




object_one = Student2("Newroz")
object_two = Teacher('Newroz')
print("\nEXample ---4---")
print(object_one == object_two)#it will give False
#but if i write
object_one = object_two
print(object_one == object_two)#It will give true now they have same location in memory
#########
#But if i want compare without care about location just compare the value of objects i should add dunder methods __eq__


#EXample ----5----
class Teacher:
    def __init__(self, last_name):
        self.last_name= last_name
    def __eq__(self,other):
          if other.name == self.last_name:
                return True
          return False



class Student2:
    def __init__(self, name):
        self.name = name
        

    def __eq__(self,other):
        
       if other.last_name == self.name:
            return True
       return False


object_one = Student2("Newroz")
object_two = Teacher('Newroz')
print("\nEXample ---5---")
print(object_one == object_two)
#if remove one __eq__ from secound class the comariton will still work because the first class will work and it have __eq__
#but if i remove from first class it will don't work and give False cause the first class control but the better soultion add __eq__ to both class




#Example --6--
# I WANT TO CHECK IF SECOND CLASS HAVE ATTRBUTE 'NAME' LIKE FIRST CLASS
#And compare two value objects
class Student2:
    def __init__(self, name):
        self.name = name




class Teacher:
    def __init__(self,last_name):
        self.last_name = last_name

object_one = Student2("Newroz")
object_two = Teacher('Newroz')
print("is object_one == object_two : ", (object_one == object_two))#it's compare is this objects have same the address in memory










#Example --7--
class Student2:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other): # other is the object_two while object_one is the first instance or this(this Student object)
        if hasattr(other, 'name'): # hasattr mean is other have attribute name If it is True, it will start the comparison in the second condition.
            print(f' name == name  other have same attrbute')
            if other.name == self.name: #to compare is  value two objects same 
                return True
        return False


class Teacher:
    def __init__(self,name):
        self.name = name

object_one = Student2("Newroz")
object_two = Teacher('Newroz')
print("is object_one == object_two : ", (object_one == object_two))
#hasattr() function is used  checks if the object has this attribute or not