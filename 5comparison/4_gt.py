# see https://www.geeksforgeeks.org/python/customize-your-python-class-with-magic-or-dunder-methods/
# Add more examples and explain more 



#Example --1--
import time#we import time module to get time 
class ObjectCreationTime(object):#object is 'old version python' and just Python’s built-in parent class; ObjectCreationTime('obj1') creates an object named obj1 from your class (same for obj2).
    def __init__(self, objName):
        self._created = time.time()#'time.time()': it's give you  time from 1970 until now in seconds 
        self._objName = objName

    def __lt__(self, other):#__lt__: to compare objects when we write '<' this function will work
        print('Creation Time:\n'
              '% s:% f\n % s:% f' %(self._objName, self._created,
                                 other._objName, other._created))
        return self._created < other._created

    def __gt__(self, other):#__gt__:to compare objects when we write '>' this function will work
        print('Creation Time:\n'
              '% s:% f\n % s:% f' %(self._objName, self._created,
                                 other._objName, other._created))
        return self._created > other._created

obj1 = ObjectCreationTime('obj1')#we hive name for first object 'obj1'
obj2 = ObjectCreationTime('obj2')#we give name for second object 'obj2'

print("\nExample ---1---")
print(obj1 < obj2)#when we write '<' now '__lt__' start work
print(obj1 > obj2)#when we write '>' now '__gt__' start work




#Example --2--
class Book:
 def __init__(self,title,pages):#we made two attribute for this class 
     self.title=title
     self.pages=pages
     
 def __gt__(self,other):#__gt__: method dunder method to compare objects when we write '>' this function will work
     if not isinstance(other,Book):#we check if other and self are same type or not if not then we return 'NotImplemented' mean other is != book
         return 'NotImplemented'
     return self.pages > other.pages
 
book1=Book("python Basics",350)
book2=Book("Advanced coding",250)

print("\nExample ---2---")
print(book1 > book2)#when we write '>' now '__gt__' start work and compare pages of book1 and book2 and return True because 350 is greater than 250
print(book2 > book1)
#Behind the Scenes: When you type book1 > book2, Python automatically translates it into book1.__gt__(book2) under the hood.




#Example--3---
'''class Book2:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __gt__(self, other):
        if not isinstance(other, Book2):
            print("If we write string insted of Book")
            return NotImplemented # mean NotImplemented if first side id not dame time it will go to other side and check if other side is same type or not if not then it will give error
            
        return self.pages > other.pages

book3 = Book2("Python Basics", 350)
print("\nExample ---3---")
print(book3 > "Hello") '''




#Example --4--
class Product:
    def __init__(self,name,price,reviews):
        self.name=name
        self.price=price
        self.reviews=reviews
        
    def __gt__(self,other):
        if isinstance(other,dict):
            if "price" in other and "reviews" in other:
                if self.price == other["reviews"]:
                   return self.reviews > other["price"]
            return 'NotImplemented'
        if not isinstance(other,Product):
            return 'NotImplemented'
        if self.price==other.price:
            print(f"-> Tie on prie ({self.price})! checing reviews...")
            return self.reviews >other.reviews
        return self.price>other.price
    
phone1=Product("Brand A phone",price=500,reviews=120)
phone2=Product("Brand B phone",price=500,reviews=250)
phone1=Product("Brand C phone",price=600,reviews=10)

print("\nExample ---4---")
print("The result is:")
print("phone1 > phone2",phone1 > phone2)
competitor_data={"price":500,"reviews":90}
print(phone1 > competitor_data)